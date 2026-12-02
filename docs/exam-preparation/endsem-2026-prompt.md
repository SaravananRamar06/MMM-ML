# Claude Code prompt: ME5127 end-semester preparation (3 December 2026)

Paste everything below the line into a new Claude Code session opened on this repository (`SaravananRamar06/MMM-ML`). Attach these two PDFs to the same message:

1. `ME5127_EndSem_3_December_2024.pdf`: the previous year's end-semester paper.
2. `Team_8_-_Final_Report.pdf`: the final report we submitted.

If the old paper is not attached, the appendix at the end of the prompt has a transcription of all its questions, so the trend analysis can still run.

---

## Prompt

You are helping Team 8 (Pranav, Dinesh, Saravanan, Amit) prepare for tomorrow's ME5127 *Multiscale Modelling of Materials using ML* end-semester exam (Dr Arul Kumar M, IIITDM Kancheepuram). We are second-year mechanical engineering undergraduates. Write for us the way a good textbook writes for a second-year student: clear, standard and simple, never clever or dense.

Our project is the **JC-PINN** model for porous LPBF AlSi10Mg and its use in an ANSYS USERMAT for an aircraft wing-rib bracket. The attached `Team_8_-_Final_Report.pdf` is the report the examiner has read. This repository holds the code, saved results and earlier study material.

### Step 0: Read before writing

1. Read `AGENTS.md`, `README.md`, `docs/decisions.md` and `docs/open-questions.md`. Follow every rule in `AGENTS.md`. In particular, do not edit the locked run, do not retrain or tune anything, and do not ask again about facts it lists as resolved.
2. Read **all 24 pages** of the old paper and **all 27 pages** of our submitted report. Use the `pages` parameter, a few pages at a time.
3. Read the sources you will draw answers from:
   - `report/numbers.json`, where every quoted project number comes from
   - `docs/exam-preparation/complete-study-guide.md`, the most complete and current guide; check its numbers against `numbers.json`
   - `docs/exam-preparation/viva-bank.md` and `docs/exam-preparation/study-handbook.md`
   - `docs/spec.md`, `configs/jc_pinn.json`, `src/jc_pinn.py`
   - `umat/templates/jc_pinn_core.f.in` (return mapping, `HARD`, the consistent tangent `DDSDDE`) and `umat/README.md`
   - `reports/jc_pinn_20261107/README.md` and `ERRATA.md`
   - The bracket result READMEs listed under "Evidence map" in `docs/exam-preparation/README.md`, including mesh, coupled porosity and `crack2d_2026-11-20`
4. Where the repository and the submitted report disagree, use the repository value, which is the authority, and also give the report's value and page. The examiner will quote the report.

### Step 1: Find the trend in last year's questions

The old paper has two parts:

- **Part A** (25 points, 2 hours): one case study with 5 questions of 5 points each. Last year it was LOCA in zirconium fuel cladding.
- **Part B** (25 points, 1 hour): a different question set for each team, based on that team's own project report. Each set has four 4-point questions and one 9-point question.

Do the following:

1. Make a table of **every Part B question for every team** (Teams 1–7, 9, 11 and 12). Give the team, question number, marks and the question in short form.
2. Sort the questions into **categories**. These are a minimum; add any others you find:
   - user-material/FE numerics (Et, the material Jacobian, how an ML law goes into the user-material subroutine, flowcharts). Last year's paper calls this subroutine a "UMAT"; for us it is the ANSYS USERMAT
   - how heterogeneous microstructure is represented in FEM
   - choice and meaning of the constitutive law (Johnson–Cook, polynomial vs JC, comparison with Hall–Petch or Taylor)
   - whether a fitted equation agrees with a stated property, such as "yield strength 300 MPa"
   - ranking input features by their effect on plastic deformation
   - "explain this statement taken from your report"
   - "explain this figure or result: is it reasonable, and why is it counter-intuitive?"
   - mesh size, element type and symmetry
   - alternative ML models
   - basic materials physics (dislocations, grain size, toughness)
3. For each category, give the **number of teams asked**, the **typical marks**, and the **examiner's style**. For example, he quotes a sentence or equation from the report and asks for a justification, or he points at a figure whose values look wrong (negative stress of order 10⁻¹⁵, strain of 300, a trend that violates Hall–Petch, uniform stress where failure is expected).
4. Describe the pattern in the **9-point question**: what kind of question it usually is and what a full answer needs.
5. Describe the **Part A template**, which can carry over to any new case study: (i) microstructural features that control the phenomenon, with length scales, models and governing equations; (ii) whether a particular mechanism (last year, phase transformation) must be modelled, and how within a multiscale framework; (iii) the multiscale FEM set-up: geometry, boundary conditions, multiscale constitutive law and key outputs; (iv) the best ML model for scale bridging and its minimum performance requirements in a safety-critical case; (v) whether multiscale modelling can prevent the failure, and if not, an alternative.
6. End the step with a short **"What this means for Team 8 tomorrow"** section.

Save this as `docs/exam-preparation/endsem-2026/01-trend-analysis.md`.

### Step 2: Predict the Team 8 questions

Using the trend, write the **Part B questions most likely to be asked of Team 8**. Map each category onto our project. For example, last year's "What is Et in the UMAT code?" becomes "What is the consistent tangent in our ANSYS USERMAT (the `dsdePl` output, computed as `DDSDDE` in the core routine from the slope `HARD`), how is it computed, and where does ANSYS use it?". "Heterogeneous microstructure in FEM" becomes "How are the pores represented in the bracket model?".

Go through the submitted report **the way the examiner does**. Find every sentence, equation, table and figure he could quote or challenge. At least cover these:

- the modified Johnson–Cook law (Equation 1): the minus sign in [A − Bεⁿ], the [G/G₀]^q and [1 − φ]^r terms, ε̇* = ε̇/10⁻⁵, T* with 30 °C and 600 °C, and why r went to its lower bound (0)
- every supplied curve softens, so stress falls as strain rises. Is that physical? What could cause it, and what can we *not* claim?
- E11 is total strain but was treated as plastic strain, and there is no elastic segment in the data
- φ = 1 − ρ/2700, and G = 25300(1 − φ) as a Voigt upper bound that "gives a lower estimate" of the porosity effect
- the JC-PINN structure: σ = σ_JC · exp(δ); 5–16–16–1 tanh; 385 parameters (show the count); the last layer starts at zero; standardised inputs and log₁₀ ε̇; an ensemble of 5 combined by geometric mean; Adam followed by L-BFGS; weight decay; Sobol collocation points; the selected λ = 0
- the 36/37 split by case, case-wise CV vs whole-group hold-out, the balanced selection score, the lock, and "not a blind test"
- the metrics: RMSE, R², points within ±1 MPa, mean signed error
- why we chose the JC-PINN when the plain MLP was better on the random split (0.143 vs 0.439 MPa) and the control without Equation 1 was better again (0.338 MPa)
- why JC + NN rather than a polynomial, a plain MLP or Equation 1 alone (Figure 5, case 60)
- ranking the inputs (strain, strain rate, temperature, density/porosity, G) using our one-at-a-time numbers (Figure 12)
- the porosity effect: only 0.34 % from 0 to 7.85 % porosity. Is that counter-intuitive, and how do we defend it honestly?
- the USERMAT: J2 radial return, the residual, the consistent tangent, the flowchart from saved weights to Fortran to ANSYS, and the verification (2e-15, 1.2e-5 MPa)
- the bracket FE model: SOLID186, 7,304 elements, the boundary conditions, why the upper half of the bore is displaced by U_Y = +2 mm (and why displacement control rather than force control), the corrected load case, and why no symmetry plane is used
- Figure 14 (elastic 281.5 kN, EP 220.5 kN, JC-PINN peak 100.5 kN then falling): why the curves differ and whether that is reasonable
- Figure 15: the stress contour, the R10 fillet, and high stress at the fixed faces
- the mesh study: halving the element size dropped the peak by 9.8 %, which is more than the porosity effect. Explain localisation with a softening law and the missing length scale (Figures 18–20), and what regularisation would fix it.
- a flow stress held constant beyond ε = 0.0999, while 102 elements went past it
- the critical flaw length: first-yield load 35.9 kN, the 1.15 fitting factor, the BS 7910 Option 1 FAD equation, K_r and L_r, the interaction integral, PLANE183 with singular crack-tip elements, K_mat = 36–50 MPa√m, and why "CL > 30 mm" is a bound and not a value
- the limits: no experiments, units confirmed by the user, no data above 200 °C (Figure 13 at 300 °C), and reproducibility across platforms
- alternative ML models we could have used, with their pros and cons for this data
- basic background the examiner likes: dislocations and plastic flow, why porosity lowers stiffness and strength, strain-rate and temperature effects, and LPBF defects

Give each question a **likelihood** (High, Medium or Low) with the evidence: "asked of N teams last year" or "the report invites this challenge on page X". Give it the **marks** it would probably carry (4 or 9). Aim for **40–60 questions**, grouped by category, with the highest likelihood first.

### Step 3: Answer every question in textbook style

For **every** predicted question, write the answer in exactly this structure:

```
### Q<n>. <question>  [<4 or 9> marks · Likelihood: <High/Medium/Low>]
Why it may be asked: <one line: the trend evidence or the report page>

**Key idea.** 2–3 plain sentences that state the core answer first.

**Explanation.** Build from the basics, like a textbook section:
  1. The general concept, defined simply (what it is and why it exists).
  2. The equation, if there is one, with every symbol defined and its unit given.
  3. How it works, step by step.
  4. How it appears in OUR project: what we did, with numbers and their source file.
  Use a small ASCII diagram, table or flowchart when it helps; flowcharts are compulsory where the question asks for one.

**Worked number (if relevant).** A short calculation using our values, e.g. the 385-parameter count, φ from ρ, G(φ), the K_r/L_r check.

**Exam answer: write this.** The answer to write in the exam, sized to the marks:
  4 marks: about 120–200 words, or 5–8 numbered points with any equation.
  9 marks: about 350–500 words, with a labelled sketch or flowchart described in words, and a conclusion.

**Common mistakes / what the examiner looks for.** 2–4 bullets.
**Likely follow-up.** 1–2 follow-up questions, each with a one-line answer.
```

**Writing rules. Follow these strictly.**

- **USERMAT, not UMAT.** Our user material is the ANSYS USERMAT (`umat/jc_pinn_usermat3d.F`), run in ANSYS MAPDL 2024 R1. Always call it "USERMAT" and never call it "UMAT" when you mean our work. The folder `umat/` keeps its name. UMAT is the Abaqus name for the same kind of subroutine. If the examiner says "UMAT", answer in terms of our USERMAT and add one line explaining that UMAT is the Abaqus equivalent. We used no Abaqus, so do not describe an Abaqus model.
- Use plain English, short sentences, active voice and UK spelling. Keep one idea per paragraph.
- Define every technical term the first time it appears, in one simple sentence. No unexplained jargon or acronyms.
- Go from simple to detailed: the idea first, then the equation, then our numbers.
- Every project number must come from `report/numbers.json`, a saved result file or the submitted report. Cite the file or page in brackets, e.g. `(numbers.json: TestMean)` or `(report p. 15, Table 1)`. Never invent a number, load, porosity relation, toughness value or experimental result.
- Label **general textbook background** (e.g. Hall–Petch, Taylor hardening, Gibson–Ashby, Orowan) clearly as background and not as our result. If you give a literature value, name the source. If you cannot cite one, say it is not verified.
- Be honest about the limits (`AGENTS.md`, "State the limits"). When the report has a weakness, give the honest defence: what we found, why it happens, what we would do next. Never pretend the weakness is not there.
- Do not make it complex. If a derivation is long, give the result and a 3-line intuition instead.

Save the answers as `docs/exam-preparation/endsem-2026/02-part-b-question-bank.md`. Put a contents list at the top that links to each question.

### Step 4: Part A case-study framework

The Part A case study tomorrow will probably be a new topic. Prepare a **reusable answer framework** for the five Part A question types found in Step 1. Save it as `docs/exam-preparation/endsem-2026/03-part-a-framework.md`, with these sections:

1. **The length-scale ladder.** Electronic/atomistic (DFT, MD), dislocation (DD), grain or crystal (crystal plasticity, phase field), RVE/homogenisation, and component FEM. For each scale give the length and time scale, the typical model, its governing equation in simple form, its inputs and outputs, and what it passes up to the next scale. Present this as a single clear table, followed by short explanations.
2. **A standard governing-equation sheet.** Include equilibrium ∇·σ + b = 0, Hooke's law, J2 yield and the flow rule, Johnson–Cook, Norton/power-law creep with Arrhenius dependence, Taylor τ = αGb√ρ, Hall–Petch, the CP slip law, JMAK and Koistinen–Marburger for phase transformation, Allen–Cahn/Cahn–Hilliard for phase field, Fourier heat conduction, and K_I = Yσ√(πa). Give one line on what each is used for.
3. **A template answer for each of the five question types.** Give it as headings and bullet points that can be filled in for any material or failure case.
4. **Worked example 1: last year's LOCA paper.** Answer all five questions in full, in the same textbook style, using only the information in that paper plus standard background, labelled as such.
5. **Worked example 2: our own domain**, porous AM AlSi10Mg in an aircraft bracket, using the same five question types.
6. **Short adaptation notes** (a few bullets each) for themes that appeared in last year's team projects: welding/HAZ, grain-size effects, dislocation density, heat pipes, and pressure vessels/gas cylinders.
7. **The ML requirements checklist for safety-critical use.** Cover accuracy against data scatter (RMSE, R²), extrapolation tests (group hold-out), physical consistency (signs, monotonicity, positivity), uncertainty quantification (ensemble spread), speed inside FE, verification against the solver, and validation against experiments. Use our project as the example of each item.

### Step 5: One-page revision sheet

Write `docs/exam-preparation/endsem-2026/04-revision-sheet.md`. It should fit about two printed pages and contain:

- the 15 formulas we must be able to write from memory
- the 25 project numbers we must know, each with its meaning and source
- a 10-line "project story" for opening any answer
- the 8 most likely questions, each with a 2-line answer.

Then write `docs/exam-preparation/endsem-2026/README.md` with the reading order, and add one line linking to it from `docs/exam-preparation/README.md`.

### Step 6: Check, then commit

1. **Check the numbers.** For every project number you quoted, confirm it matches `report/numbers.json`, a saved result file or the submitted report. Add a "Numbers check" table at the end of `02-part-b-question-bank.md` that lists each number and its source. Fix any mismatch, or flag it.
2. **Check the coverage.** Every category from Step 1 must have at least two predicted questions with full answers in Step 3. Every Part B question from last year must map to at least one Team 8 question.
3. **Check the readability.** Re-read three answers chosen at random as a second-year student would. Rewrite any sentence longer than about 30 words, and any term used before it is defined.
4. Optionally, build a printable PDF of the folder in `output/pdf/`, using the same approach as `scripts/build_study_guide.cjs`. If that is not straightforward in this environment, skip it and say so.
5. Commit and push following the `AGENTS.md` commit rule, with focused commits. **Do not commit the two PDFs I attached.** The old paper is the instructor's material, and the submitted report already exists elsewhere. Do not change any file under `reports/` (`git diff --stat reports/` must be empty). Report the pushed commit IDs.

When you finish, give me a short summary. It should list the top 10 most likely questions and the files to read, in order.

---

### Appendix: last year's questions (transcribed from `ME5127_EndSem_3_December_2024.pdf`)

Use this if the PDF is not attached, and check it against the PDF if it is. Where these questions say "UMAT", that is last year's wording for other teams' Abaqus subroutines. Our equivalent is the ANSYS USERMAT.

**Paper format.** 50 points, 3 hours (9:30–12:30). Part A: case study on LOCA, 25 points, 2 hours. Part B: term-project-based exam, 25 points, 1 hour.

**Part A background topics** (given as reading before the questions):
1. Light water reactors (PWR/BWR, primary and secondary loops, RPV, coolant, UO₂ fuel in Zircaloy rods)
2. Zirconium alloys in the nuclear industry (low neutron absorption, corrosion resistance, hydrogen embrittlement)
3. Zr in the fuel assembly: cladding at 280–320 °C, multi-axial loads, irradiation hardening, ⟨a⟩ and ⟨c⟩ loops, and LOCA/RIA with heating at 5–100 °C/s above the β-transus, ballooning, quench, and the oxide/α/prior-β microstructure
4. Fukushima: loss of coolant, and hydrogen explosions from Zr–steam oxidation
5. LOCA and the three barriers (cladding, primary circuit, containment), break sizes, LB-LOCA, and the ENIGMA code's gaps (creep, oxidation, hydriding, phase change, failure)
6. Phases of Zr alloys: hcp α and bcc β, Nb as a β-stabiliser, the composition table (Zircaloy-2/4, M5, ZIRLO, Zr-2.5Nb), and the Zr–Nb phase diagram
7. Microstructure: cold-worked elongated grains vs recrystallised equiaxed grains, and β nucleation at α grain boundaries (allotriomorphs) and inside grains (plates)
8. Deformation mechanisms: hcp α slip systems (prismatic, basal, pyramidal ⟨a⟩ and ⟨c+a⟩) and twinning, β above 830 °C in Zircaloy-4, and bcc slip families {110}, {112}, {123}⟨111⟩
9. LOCA data: temperature (with and without an RFRD device), pressure and break mass-flow histories
10. A sample LOCA FE simulation: a 2D axisymmetric REBEKA-type Zircaloy-4 tube (9.3/10.75 mm diameters, 200 mm long), spherical end caps, a 1 % temperature bump at the centre, 300,000 elements, P = 6, 10 and 14 MPa, a ramp of 1 K/s from 573 K, and hoop-stress histories comparing a physics-based creep model with a simplified power-law model (earlier burst at 14 MPa, attributed to primary creep)

**Part A questions (5 points each)**
1. What microstructural features may control the LOCA condition? How do we account for them in macroscale LOCA simulations? (Explain with length scales, model selection and key governing equations.)
2. Is it necessary to account for phase transformation during LOCA simulations? If so, how, within the multiscale framework?
3. Detail the multiscale FEM simulation for LOCA: model geometry, boundary conditions and multiscale constitutive law. List the key output variables to extract and analyse.
4. If ML is used for scale bridging to simulate LOCA, what is the best ML model, and what are its minimum performance requirements for simulating a highly sensitive nuclear accident condition?
5. Can LOCA be avoided with the help of multiscale material-modelling findings? If so, how? If not, propose an alternative solution.

**Part B questions** (Q1–Q4 are 4 points each; Q5 is 9 points)

- **Team 1:** (1) Explain g(x) = g₀ + (g_max − g₀)e^(−αx), from the report. (2) What is Et in the UMAT code, how is it calculated, and where is it used in the FE scheme? (3) Write and describe the Johnson–Cook model. (4) Explain: "Tetrahedral mesh of global seed size 5 is made so that different elements of differing grain size can be accessed to plot the various stress vs strain graph". (5) The literature says failure in welded plates most likely occurs in the HAZ, but the FEM shows almost uniform stress in the base and weld metal except at the left end of the base metal (Abaqus Mises contour). Why the discrepancy?
- **Team 2:** (1) What is the Jacobian matrix for plasticity, how is it calculated, and where is it used? (2) How do you account for heterogeneous microstructure in FEM? (3) What is the minimum polynomial degree needed to capture the plastic response of an aluminium alloy? (4) Explain with a schematic and equation: "Tetrahedral was chosen as it was easier to fit it around the holes over the hex element". (5) Explain the grain-size effect on stress in the simulated L-angle (max von Mises rises from about 770 to 1300 MPa as grain size goes from 10 to 100 µm). Why is it counter-intuitive, and why does it violate Hall–Petch?
- **Team 3:** (1) Et in UMAT: what it is, how it is calculated, and where it is used. (2) Is temperature variation included? If not, how did you analyse the thermal efficiency of heat pipes? (3) How is heterogeneous microstructure accounted for in FEM? (4) Explain "The optimal grain size for copper heat pipes is around 10–20 microns…". How did you measure thermal conductivity? (5) Explain the "Strain vs Stress with microstructure included" plot (strain 0–300, stress 0 to −2.5×10⁻¹⁵). Explain the x and y values. Is it reasonable? If not, why?
- **Team 4:** (1) Et in UMAT. (2) The underlying reason for the chosen law Stress = (A + B·strainⁿ)·(strain rate)^m·(Grain)^p. (3) Compare Hall–Petch with the ML equation σ = (750.1 + 1362.6 ε^0.785)·ε̇^0.051·d^−0.044, and explain any differences. (4) Rank strain, strain rate and grain size by their sensitivity on plastic deformation, with reasons. (5) Justify "the optimum grain size is 1 micron". Why not nano-size grains? If they are wanted, how would you include them in the framework?
- **Team 5:** (1) The Jacobian matrix for plasticity: how it is calculated and where it is used. (2) Heterogeneous microstructure in FEM. (3) The chosen yield strength is 300 MPa. Is it compatible with the reported ML equation σ(ε, SR, GS) = 429.04 + … (a quadratic polynomial)? If not, what is the effect on the FEM results? (4) The observed effect of grain size on plasticity. (5) Explain the plots (von Mises stress vs equivalent strain for each grain size at strain rates 10⁻² to 10⁻⁵, with spiky curves) and list the key findings.
- **Team 6:** (1) The role of dislocation density in plastic deformation, with equations and/or a schematic. (2) Why was the JC model chosen for the ML part instead of a regular polynomial? (3) Et in UMAT. (4) Was geometric symmetry applied? If not, why? (5) Summarise the effect of strain rate and dislocation density on plasticity and stress distribution (I-section with loads and BCs, and a stress contour).
- **Team 7:** (1) Explain "Finer grains also enhance toughness, especially important for pressure vessels like gas cylinders…". What is the relationship between grain size and toughness? (2) What is the "material Jacobian matrix" in UMAT, how is it calculated, and where is it used? (3) Heterogeneous microstructure in FEM. (4) Rank strain, strain rate and grain size by sensitivity. (5) The effect of mesh size and type on the sensitivity of grain size and strain rate on the observed plastic deformation.
- **Team 9:** (1) Suggest an alternative ML model or approach for a microstructure-sensitive constitutive law. (2) How is the ML-derived law put into the UMAT code? Explain with a flowchart. (3) Heterogeneous microstructure in FEM. (4) Rank strain, strain rate and grain size by sensitivity. (5) The effect of mesh size and type on the sensitivity of grain size and strain rate.
- **Team 11:** (1) Compare Taylor's equation for flow strength with the ML equation σ = 1006.08·ε^0.1471·ε̇^0.0127·ρ^0.0213, and explain any differences. (2) ML law into UMAT, with a flowchart. (3) Heterogeneous microstructure in FEM. (4) Rank strain, strain rate and dislocation density by sensitivity. (5) The effect of mesh size and type on the sensitivity of dislocation density and strain rate.
- **Team 12:** (1) An alternative ML model or approach for a microstructure-sensitive law. (2) ML law into UMAT, with a flowchart. (3) Heterogeneous microstructure in FEM. (4) The chosen yield strength is 300 MPa. Is it compatible with the reported quadratic ML equation (constant 428.5 + …)? If not, what is the effect on FEM? (5) The effect of mesh size and type on the sensitivity of grain size and strain rate.

(No Team 8 or Team 10 set appears in last year's paper.)
