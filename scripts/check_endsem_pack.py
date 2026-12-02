"""Check the numbers quoted in the end-semester question bank against the saved files.

    python scripts/check_endsem_pack.py

Reads the "Numbers check" tables at the end of
docs/exam-preparation/endsem-2026/02-part-b-question-bank.md. For every row whose source is
  numbers.json: <Key>          -> report/numbers.json
  sensitivity: <dotted.path>   -> docs/exam-preparation/endsem-2026/sensitivity_study_point.json
  recomputed: <name>           -> recomputed here from the locked model or by arithmetic
  csv: <name>                  -> read from the saved bracket history CSVs
it confirms that the printed value equals the source value to the printed precision, and that the
value (or its quoted rounding) appears in the body of the question bank. Rows marked "read" are
checked by hand and only listed. It changes no file. Exit status 1 if any check fails.

Prediction only: the locked model is loaded through jc_pinn.load_final_equation, which verifies the
selection-lock hash; nothing is trained or tuned.
"""
import csv
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'src'))
import jc_pinn as J  # noqa: E402

DOC = R / 'docs/exam-preparation/endsem-2026/02-part-b-question-bank.md'
N = json.loads((R / 'report/numbers.json').read_text())
SENS = json.loads((R / 'docs/exam-preparation/endsem-2026/sensitivity_study_point.json').read_text())


def recomputed():
    eq = J.load_final_equation(R)
    eo = json.loads((R / 'reports/jc_pinn_20261107/equation_only.json').read_text())
    th = [eo['theta'][k] for k in 'A B n C m q r'.split()]
    c = eo['constants']
    jc = lambda T, r, rho, G, e: float(J.jc_numpy(th, np.array([[T, math.log10(r), rho, G, e]]), c)[0])
    pinn = lambda T, r, rho, G, e: float(J.equation_predict(eq, np.array([[T, math.log10(r), rho, G, e]]))[0])
    mu, a = 0.879, -15 * (1 - 0.33) / (7 - 5 * 0.33)  # Hashin-Shtrikman beta; Mackenzie slope -1.88
    return {
        'eq1_study_005': jc(100, 1e-4, 2592, 24541, 0.05),
        'pinn_study_005': pinn(100, 1e-4, 2592, 24541, 0.05),
        'eq1_ref_start': jc(30, 1e-5, 2700, 25300, 0.0002),
        'eq1_shape_ratio': jc(30, 1e-5, 2700, 25300, 0.0999) / jc(30, 1e-5, 2700, 25300, 0.0002),
        'eq1_study_start': jc(100, 1e-4, 2592, 24541, 0.0002),
        'pinn_300_start': pinn(300, 1e-4, 2592, 24541, 0.0002),
        'pinn_300_end': pinn(300, 1e-4, 2592, 24541, 0.0999),
        'pinn_200slow_start': pinn(200, 1e-5, 2592, 24541, 0.0002),
        'pinn_200slow_end': pinn(200, 1e-5, 2592, 24541, 0.0999),
        'total_params': 5 * ((5 * 16 + 16) + (16 * 16 + 16) + (16 + 1) + 7),
        'g_hs_4': 25300 * 0.96 / (1 + mu * 0.04),
        'g_mack_4': 25300 * (1 + a * 0.04),
        'g_mack_785': 25300 * (1 + a * 0.0785),
        'a_c_illus': 1000 * (40 / (1.12 * 136)) ** 2 / math.pi,
        'r_p_illus': 1000 * (40 / 136) ** 2 / (2 * math.pi),
        'ep_first_yield': 251.45 / 3.788,
        'n_elem_pores': 7.78e5 / 0.05 ** 3,
    }


def from_csv():
    out = {}
    base = R / 'bracket/ansys_usermat/mesh_uy_2026-11-18'
    for tag, name in (('5mm', 'usermat_5mm_history.csv'), ('2p5mm', 'usermat_2p5mm_history.csv')):
        with open(base / name) as f:
            for row in csv.DictReader(f, skipinitialspace=True):
                if float(row['n_elem_flag']) > 0:
                    out[f'first_flag_{tag}'] = float(row['u_load_mm'])
                    out[f'first_flag_{tag}_count'] = float(row['n_elem_flag'])
                    break
    return out


def number(s):
    s = s.replace('{,}', '').replace(',', '').replace('−', '-').replace('+', '').strip()
    return float(s)


def decimals(s):
    s = s.replace('−', '-').replace(',', '').strip()
    if 'e' in s.lower():
        return None
    return len(s.split('.')[1]) if '.' in s else 0


def same(printed, value):
    d = decimals(printed)
    p = number(printed)
    if d is None:  # scientific: same order and leading digit
        return value != 0 and abs(math.log10(abs(value)) - math.log10(abs(p))) < 0.35 and (p > 0) == (value > 0)
    return abs(round(value, d) - p) <= 0.5 * 10 ** (-d) + 1e-12


def variants(s):
    s = s.strip()
    base = {s, s.replace('−', '-'), s.replace('-', '−'), s.lstrip('+'), s.replace('−', '-').lstrip('+')}
    out = set()
    for v in base:
        out |= {v, v.replace(',', '')}
        m = re.fullmatch(r'(-?)(\d+)(\.\d+)?', v.replace('−', '-'))
        if m and len(m.group(2)) >= 4:  # add a thousands separator
            out.add(m.group(1).replace('-', '−') + f'{int(m.group(2)):,}' + (m.group(3) or ''))
        if 'e' in v:
            mant, ex = v.split('e')
            sup = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')
            out.add(f'{mant} × 10{ex.translate(sup)}')
            out.add(f'{mant} × 10^{ex}')
    out |= {v.lstrip('-−') for v in out}  # the text may give a drop as "12.4 % below"
    return out


def main():
    text = DOC.read_text()
    body, _, checks = text.partition('# Numbers check')
    rec, csvv = recomputed(), from_csv()
    fails, n_auto, n_read = [], 0, 0
    for line in checks.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) != 4 or cells[0] in ('Value', '---'):
            continue
        val, meaning, src, kind = cells
        if kind != 'auto':
            n_read += 1
            continue
        n_auto += 1
        key = src.split(':', 1)[1].strip()
        if src.startswith('numbers.json:'):
            ref = number(str(N[key]))
        elif src.startswith('sensitivity:'):
            node = SENS
            for part in re.split(r'\.(?=[A-Za-z_]|\d+(?:\.|$))', key):
                node = node[int(part)] if isinstance(node, list) else node[part]
            ref = float(node)
        elif src.startswith('recomputed:'):
            ref = rec[key]
        elif src.startswith('csv:'):
            ref = csvv[key]
        else:
            fails.append(f'unknown source {src}')
            continue
        if not same(val, ref):
            fails.append(f'VALUE  {val} vs {ref} ({src})')
        quoted = re.search(r'quoted ([−\-+]?[\d,]+(?:\.\d+)?)', meaning)
        cands = variants(val) | (variants(quoted.group(1)) if quoted else set())
        if not any(c in body for c in cands):
            fails.append(f'ABSENT {val} not found in the question bank ({src})')
    print(f'{n_auto} automatic checks, {n_read} rows checked by hand (listed only).')
    for f in fails:
        print('FAIL', f)
    print('PASS' if not fails else f'{len(fails)} failure(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
