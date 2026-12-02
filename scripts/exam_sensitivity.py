"""One-at-a-time input sensitivities and the flow-curve slope at the study point (exam study aid).

    python scripts/exam_sensitivity.py

Post-hoc and prediction only. It loads the locked JC-PINN (`reports/jc_pinn_20261107/equation.json`,
checked against its selection lock), evaluates it, and writes
`docs/exam-preparation/endsem-2026/sensitivity_study_point.json`. Nothing is trained, fitted, selected or
tuned, no test case is read, and no file under `reports/` is changed.

What it computes, at the original study point (100 degC, 1e-4 1/s, rho 2592 kg/m3, G 24541 MPa, nu 0.33):
- for each input, the predicted curve at the two ends of the input's data range (the other inputs held at the
  study point): stress at the first and last grid strain and the mean over the 120-point curve, with the
  percentage change of the curve mean; strain itself is varied along the study-point curve;
- the slope H = d sigma / d eps_p of the study-point flow curve by central differences, and the uniaxial
  tangent against total strain E_t = E H / (E + H) with E = 2 G (1 + nu).
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import jc_pinn as J  # noqa: E402

OUT = ROOT / 'docs/exam-preparation/endsem-2026/sensitivity_study_point.json'
STUDY = {'T': 100.0, 'rate': 1e-4, 'rho': 2592.0, 'G': 24541.0}
NU = 0.33
RANGES = {  # data range of each input (configs/jc_pinn.json and the supplied design levels)
    'T': (30.0, 200.0),
    'rate': (1e-5, 1e-3),
    'rho': (2488.05, 2700.0),
    'G': (23313.95, 25300.0),
}


def curve(eq, T, rate, rho, G):
    grid, s = J.predict_curves(eq, [[T, rate, rho, G]])
    return grid, s[0]


def summary(s):
    return {'at_0.0002_MPa': round(float(s[0]), 2), 'at_0.0999_MPa': round(float(s[-1]), 2),
            'curve_mean_MPa': round(float(np.mean(s)), 2)}


def main():
    eq = J.load_final_equation(ROOT)
    _, base = curve(eq, **STUDY)
    effects = {}
    for name, (lo, hi) in RANGES.items():
        a = curve(eq, **{**STUDY, name: lo})[1]
        b = curve(eq, **{**STUDY, name: hi})[1]
        effects[name] = {
            'from': lo, 'to': hi, 'low_end': summary(a), 'high_end': summary(b),
            'change_of_curve_mean_pct': round(100 * (np.mean(b) / np.mean(a) - 1), 2),
            'change_at_0.0002_pct': round(100 * (b[0] / a[0] - 1), 2),
            'change_at_0.0999_pct': round(100 * (b[-1] / a[-1] - 1), 2),
        }
    effects['strain'] = {
        'from': 0.0002, 'to': 0.0999, 'study_point_curve': summary(base),
        'change_along_curve_pct': round(100 * (base[-1] / base[0] - 1), 2),
    }
    E = 2 * STUDY['G'] * (1 + NU)
    slopes = []
    for e in (0.0002, 0.025, 0.05, 0.075, 0.0999):
        h = 1e-6
        lo, hi = max(e - h, 0.0002), min(e + h, 0.0999)
        X = np.array([[STUDY['T'], np.log10(STUDY['rate']), STUDY['rho'], STUDY['G'], x] for x in (lo, hi)])
        s_lo, s_hi = J.equation_predict(eq, X)
        H = (s_hi - s_lo) / (hi - lo)
        slopes.append({'eps_p': e, 'H_MPa': round(float(H), 1), 'E_t_MPa': round(float(E * H / (E + H)), 1)})
    mean_H = (base[-1] - base[0]) / (0.0999 - 0.0002)
    out = {
        'purpose': 'Exam study aid. Post-hoc, prediction only from the locked equation.json; nothing trained, '
                   'selected or tuned; no test case read.',
        'study_point': {**STUDY, 'nu_assumed': NU, 'E_MPa': round(E, 1), 'three_G_MPa': round(3 * STUDY['G'], 1)},
        'one_at_a_time': effects,
        'slope': {'points': slopes, 'mean_slope_0.0002_to_0.0999_MPa': round(float(mean_H), 1),
                  'mean_E_t_MPa': round(float(E * mean_H / (E + mean_H)), 1)},
        'reading': 'Each input is moved across its data range with the others held at the study point. '
                   'Strain and temperature move the stress most, then strain rate (whose sign flips along the '
                   'curve), then G; density moves it least. H < 0 everywhere (softening), but 3G + H > 0.',
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
