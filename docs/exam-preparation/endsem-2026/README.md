# End-semester examination pack, 3 December 2026

Team 8's preparation for the ME5127 *Multiscale Modelling of Materials using ML* end-semester exam (Dr Arul Kumar M). It is built from last year's paper (3 December 2024) and our submitted report (27 pages). It is study material only: nothing in the model or the locked run was changed, retrained or tuned.

## Reading order

| # | File | What it gives you | Time |
|---|---|---|---|
| 1 | [`04-revision-sheet.md`](04-revision-sheet.md) | Two pages: the 10-line project story, 15 formulas, 25 numbers and the 8 most likely questions. Read it first for orientation and again just before the exam. | 15 min |
| 2 | [`05-concepts-explained.md`](05-concepts-explained.md) | The four core ideas from the beginning: porosity, the JC-PINN, the USERMAT and the critical flaw length. Covers what each is, how it works, what it is used for and where it appears in our project, with every term defined. Read it before the question bank if any concept is unclear. | 1–1.5 h |
| 3 | [`01-trend-analysis.md`](01-trend-analysis.md) | Every Part B question from last year, sorted into categories, the examiner's style, the 9-point pattern, the Part A template and what it means for us. | 20 min |
| 4 | [`02-part-b-question-bank.md`](02-part-b-question-bank.md) | 50 predicted Part B questions with textbook answers and exam-sized answers, a coverage check and a numbers check. Start with the High questions. | 3–4 h |
| 5 | [`03-part-a-framework.md`](03-part-a-framework.md) | The Part A toolkit: the length-scale ladder, an equation sheet, five answer templates, last year's LOCA questions answered in full, our own domain, adaptation notes and the safety-critical ML checklist. | 1–2 h |
| 6 | [`04-revision-sheet.md`](04-revision-sheet.md) | Again, last thing. | 10 min |

Printable PDFs are in [`output/pdf/endsem-2026/`](../../../output/pdf/endsem-2026/) (rebuild with `node scripts/build_endsem_pack.cjs`):

- [`endsem-2026-pack.pdf`](../../../output/pdf/endsem-2026/endsem-2026-pack.pdf): the whole pack in one file, 105 A4 pages. It contains the revision sheet (p. 1), the four core ideas explained (p. 4), the trend analysis (p. 21), the question bank (p. 27) and the Part A framework (p. 94).
- One PDF per file, with the same names as the Markdown files. The revision sheet alone fits two pages.

## Supporting files

- [`sensitivity_study_point.json`](sensitivity_study_point.json): one-at-a-time input effects and the flow-curve slope at the study point, computed from the locked model by `scripts/exam_sensitivity.py` (prediction only).
- `scripts/check_endsem_pack.py`: re-checks every automatic row of the numbers check in the question bank against `report/numbers.json`, the sensitivity file, the bracket history CSVs and the locked model.

```bash
python scripts/exam_sensitivity.py
```
```bash
python scripts/check_endsem_pack.py
```

## Rules this pack follows

- Our user material is the **ANSYS USERMAT** (MAPDL 2024 R1). "UMAT" appears only when quoting last year's questions; it is the Abaqus name for the same kind of subroutine.
- Every project number comes from `report/numbers.json`, a saved result file or the submitted report, with its source. General textbook material is marked as background.
- The limits are stated: the test is not blind; the data are simulations; the units are user-confirmed without generator documentation; nothing is validated above 200 °C; nothing is experimentally validated.
- The two PDFs used to build it (last year's paper and our submitted report) are not committed.
