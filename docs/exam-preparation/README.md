# Team 8 examination and defence pack

Prepared 17 November 2026 for the entire JC-PINN / ANSYS bracket project. This is teaching material, not a new experiment or a change to the submitted model.

## Start here: the complete study guide (25 November 2026)

[`complete-study-guide.md`](complete-study-guide.md) ([printable PDF](../../output/pdf/complete-study-guide.pdf), 61 pages) is the most complete and most current guide. It follows the project in order (problem, data, Equation 1, the JC-PINN, selection and lock, test results and the control, porosity, the USERMAT and return mapping, the bracket and mesh studies, and the critical flaw length) and includes the 22 Nov results. It ends with a formula sheet, a key-number table, a glossary, 75 practice questions with model answers, 17 worked numerical problems and a list of common mistakes. Every project number in it was read from the saved result files, and its worked examples were recomputed from the locked model. Rebuild the PDF on Linux with `node scripts/build_study_guide.cjs` (needs pandoc and Playwright for Node).

**For the exam itself:** [`exam-pattern-and-predicted-questions.md`](exam-pattern-and-predicted-questions.md) ([printable PDF](../../output/pdf/exam-pattern-and-predicted-questions.pdf), 24 pages, 2 December 2026). It analyses the question pattern of the ME5127 sample paper (3 December 2024): what each team was asked in Part B, and how Part A's case study works. It then gives our most likely Part B questions with model answers (four 4-point families and six 9-point topics), a bank of quotable report statements and figures, the sample LOCA case study mapped topic-by-topic to its five questions with model answers, a template for an unseen case study, and an exam-day checklist.

**Quick revision in plain words:** [`simple-exam-qa.md`](simple-exam-qa.md) ([printable PDF](../../output/pdf/simple-exam-qa.pdf), 12 pages). It has 52 likely questions about our project, ordered by the sample paper's trend, each with a short, simple answer and the key numbers.

**The same 52 questions explained in detail:** [`detailed-exam-qa.md`](detailed-exam-qa.md) ([printable PDF](../../output/pdf/detailed-exam-qa.pdf), 38 pages). Each answer starts with a short answer to write first, then explains the concept step by step (Jacobian and Newton–Raphson, radial return, localisation, Johnson–Cook, RMSE, the FAD and others), how it appears in our project, and the trap to avoid. Same order and same numbers as the simple Q&A; background theory and round-number illustrations are labelled.

**Topics and weightage of the sample paper:** [`pyq-topics-and-weightage.md`](pyq-topics-and-weightage.md). It lists every question of the 3 December 2024 paper by team, groups the 50 Part B questions into 10 topics with their marks and share of the paper, and maps each topic to our revision material.

The guides below, from 17–18 November, remain useful for wider background theory and viva practice.

## Read in this order

For a book layout, start with the [textbook edition](../../output/pdf/project-textbook.pdf): numbered chapters and equations, linked contents, PDF bookmarks, notation, figures, viva and exercises. It uses the same audited lesson sources as the shorter guides below.

1. [Study handbook](../../output/study/study-handbook.md): material science, continuum mechanics, FEA, the neural material law, ANSYS integration, interpretation and derivations.
2. [Viva bank](../../output/study/viva-bank.md): demanding questions with defensible answers and follow-up challenges. Cover the answer and speak before reading it.
3. [Exam and presentation workbook](../../output/study/team-workbook.md): worked calculations, a timed mock exam with marking guide, a slide-by-slide rehearsal and a team preparation schedule.
4. [Interactive practice](../../output/study-practice.html): offline flashcards with topic filters and self-assessment. Open in a browser; no installation or data upload.

Printable versions are in [output/pdf](../../output/pdf/). Those PDFs were last built on 18 Nov 2026. The 22 Nov corrections (the critical-flaw-length result and the corrected-load evidence) are in these sources, the resolved Markdown guides and the interactive practice page, so rebuild the PDFs on Windows (commands below) before printing. All numerical placeholders in the teaching sources are resolved by `scripts/build_study_pack.py` from `report/numbers.json`. Install `requirements-study.txt`, then rebuild with `.venv/Scripts/python.exe scripts/build_study_pack.py`. The sources use `{{NumberKey}}` for saved project results; the generated guides and PDFs contain the actual values. No saved model result is changed.

Then run `.venv/Scripts/python.exe scripts/build_study_textbook.py` for the textbook. ReportLab handles pagination, contents and bookmarks; Matplotlib MathText typesets the display equations. Windows Georgia, Arial and Consolas fonts are used. The scientific audit and its corrections are recorded in [audit.md](audit.md).

## Authority and reading conflicts

Use `docs/decisions.md`, `docs/open-questions.md`, the lock errata and the newest saved study for current status. Some earlier guides still say units were inferred, ANSYS had not run, G(phi) was unknown, or the mesh/EP study was pending. Those statements are superseded: units and the density interpretation are user-confirmed; ANSYS has run; D5 assumes a G(phi) relation; two-mesh USERMAT and hardening-EP studies exist. Statements that the critical flaw length was not computed are also superseded: a post-hoc 2D check (20 Nov 2026, decisions F1 and F2) shows CL > 30 mm at the 35.9 kN capability-based limit load, as a bound, not a value. Generator documentation and experimental validation are still absent.

The original 4% study uses G = 24541 MPa. The later D5 coupled-porosity study uses G = 24288 MPa at 4%. Keep those two conditions distinct.

## Evidence map

- Model definition: `configs/jc_pinn.json`, `docs/spec.md`, `src/jc_pinn.py`.
- Locked weights, protocol and results: `reports/jc_pinn_20261107/`; corrections: its `ERRATA.md`.
- Quoted numerical results: `report/numbers.json` (generated by `scripts/write_latex_numbers.py`).
- ANSYS baseline setup (corrected load, UY = +2 mm on the upper half of the bore): `bracket/ansys_usermat/results_uy_2026-11-18/README.md`. The `*_2026-11-17` folders hold the superseded UX = -2 mm runs.
- Mesh dependence and refinement: `bracket/ansys_usermat/mesh_uy_2026-11-18/README.md`; hardening comparison: sibling `mesh_ep_uy_2026-11-18/`.
- Coupled porosity: `bracket/ansys_usermat/porosity_gphi_uy_2026-11-18/README.md`.
- Critical flaw length: `bracket/ansys_usermat/crack2d_2026-11-20/README.md` and `docs/proposals/limit-load-check-2026-11-20.md`.
- Local integration algorithm: `umat/templates/jc_pinn_core.f.in`; solver verification: `umat/ansys_test/results_2026-11-17/`.

## External teaching references

These support general theory, not experimental claims about our bracket. Later ANSYS documentation explains the API concepts; the actual project evidence is for MAPDL 2024 R1.

- [ANSYS: Customizing Material Behavior](https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_prog/Z7K4r1e5lcd.html): USERMAT returns stress and a consistent material Jacobian, and needs tests under several loading conditions.
- [ANSYS: consistent tangent matrix](https://lsdyna.ansys.com/the-consistent-tangent-matrix-2/): tangent consistent with the discrete return algorithm.
- [Primary AlSi10Mg microstructure / heat-treatment study](https://www.nature.com/articles/s41598-021-85047-2): process, microstructure and mechanical property relationships. The handbook's short metallurgy discussion is general background; our project has no microscopy.

## What everyone must be able to do

Explain the complete chain: processing and pores -> assumed effective properties -> material-point stress update -> FE equilibrium -> bracket reaction -> limits on interpretation. Derive the J2 return residual, explain why softening needs a length scale, explain lambda = 0, and distinguish numerical verification from physical validation. Individual contributions must be described truthfully; the suggested speaking roles do not establish authorship.
