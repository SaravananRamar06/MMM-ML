# Step 1. The trend in last year's paper

**For:** Team 8 (Pranav, Dinesh, Saravanan, Amit), ME5127 *Multiscale Modelling of Materials using ML*, end-semester examination, 3 December 2026.\
**Source:** the ME5127 end-semester paper of 3 December 2024 (24 pages; Dr Arul Kumar M). All 24 pages were read. The paper's header says "Mid-Semester Examination", but the date, the 50 points and the 3-hour duration show it is the end-semester paper.

This file answers one question: *what kind of question does this examiner ask, and what does that tell us about tomorrow?* The predicted Team 8 questions and their answers are in [`02-part-b-question-bank.md`](02-part-b-question-bank.md).

---

## 1. The format of the paper

| Part | Points | Time | What it is |
|---|---:|---:|---|
| **A** | 25 | 2 hours | One **case study** with about 13 pages of reading (text, figures, data) and then **5 questions of 5 points each**. Last year: a loss-of-coolant accident (LOCA) in zirconium-alloy fuel cladding. |
| **B** | 25 | 1 hour | A **different question set for each team**, based on that team's own project report: **four 4-point questions and one 9-point question**. |
| Total | 50 | 3 hours | 9:30 to 12:30 |

**What the timing means.** Part B gives 60 minutes for 25 points, so about 2.4 minutes per point:

- a 4-point question gets about **9–10 minutes**;
- the 9-point question gets about **20–22 minutes**.

Part A gives 120 minutes for 25 points, so about **24 minutes per 5-point question**, including reading time.

**Teams in last year's Part B.** Teams 1–7, 9, 11 and 12. There was no Team 8 or Team 10 set.

---

## 2. Every Part B question from last year

"UMAT" is last year's word for the Abaqus user-material subroutine that those teams wrote. For us the same thing is the **ANSYS USERMAT**.

The category codes are defined in Section 3. A second code in brackets is a secondary category.

| Team | Q | Marks | The question, in short | Category |
|---|---|---:|---|---|
| 1 | 1 | 4 | Explain g(x) = g₀ + (g_max − g₀)e^(−αx), an equation taken from the report. | C6 |
| 1 | 2 | 4 | What is Et in the UMAT code? How is it calculated, and where is it used in the FE scheme? | C1 |
| 1 | 3 | 4 | Write and describe the Johnson–Cook model. | C3 |
| 1 | 4 | 4 | Explain: "Tetrahedral mesh of global seed size 5 is made so that different elements of differing grain size can be accessed…". | C8 (C6) |
| 1 | 5 | **9** | Literature says welded plates fail in the heat-affected zone (HAZ), but your Abaqus von Mises contour is almost uniform except at the left end of the base metal. Why the discrepancy? | C7 |
| 2 | 1 | 4 | What is the Jacobian matrix for plasticity? How is it calculated, and where is it used? | C1 |
| 2 | 2 | 4 | How do you account for heterogeneous microstructure in the FEM simulation? | C2 |
| 2 | 3 | 4 | What is the minimum polynomial degree needed to capture the plastic response of an aluminium alloy? | C3 |
| 2 | 4 | 4 | Explain with a schematic and an equation: "Tetrahedral was chosen as it was easier to fit it around the holes over the hex element". | C8 (C6) |
| 2 | 5 | **9** | Explain the grain-size effect in your L-angle (max von Mises rises from about 770 to 1300 MPa as grain size goes from 10 to 100 µm). Why is it counter-intuitive, and why does it violate Hall–Petch? | C7 (C10) |
| 3 | 1 | 4 | What is Et in the UMAT code? How is it calculated, and where is it used? | C1 |
| 3 | 2 | 4 | Is temperature variation included? If not, how did you analyse the thermal efficiency of heat pipes? | C11 |
| 3 | 3 | 4 | How is heterogeneous microstructure accounted for in the FEM simulation? | C2 |
| 3 | 4 | 4 | Explain "The optimal grain size for copper heat pipes is around 10–20 microns…". How did you measure thermal conductivity? | C6 (C11) |
| 3 | 5 | **9** | Explain the "Strain vs Stress with microstructure included" plot (strain 0 to 300, stress 0 to −2.5 × 10⁻¹⁵). Explain the x and y values. Is it reasonable? If not, why? | C7 |
| 4 | 1 | 4 | What is Et in the UMAT code? How is it calculated, and where is it used? | C1 |
| 4 | 2 | 4 | State the underlying reason for the chosen law σ = (A + Bεⁿ)·ε̇^m·(Grain)^p. | C3 |
| 4 | 3 | 4 | Compare Hall–Petch with the ML equation σ = (750.1 + 1362.6 ε^0.785)·ε̇^0.051·d^−0.044, and explain any differences. | C3 (C10) |
| 4 | 4 | 4 | Rank strain, strain rate and grain size by their sensitivity on plastic deformation, with reasons. | C5 |
| 4 | 5 | **9** | Justify "the optimum grain size is 1 micron". Why not nano-size grains? If wanted, how would you include them in your framework? | C6 (C10) |
| 5 | 1 | 4 | What is the Jacobian matrix for plasticity? How is it calculated, and where is it used? | C1 |
| 5 | 2 | 4 | How do you account for heterogeneous microstructure in the FEM simulation? | C2 |
| 5 | 3 | 4 | The chosen yield strength is 300 MPa. Is it compatible with your ML equation σ(ε, SR, GS) = 429.04 + … (a quadratic polynomial)? If not, what is the effect on the FEM results? | C4 |
| 5 | 4 | 4 | What is the observed effect of grain size on plasticity in your project? | C10 |
| 5 | 5 | **9** | Explain the plots (von Mises stress against equivalent strain for each grain size, at rates 10⁻² to 10⁻⁵, with spiky curves) and list the key findings. | C7 |
| 6 | 1 | 4 | What is the role of dislocation density in plastic deformation? Use equations and/or a schematic. | C10 |
| 6 | 2 | 4 | Why was the JC model chosen for the ML part instead of a regular polynomial? | C3 |
| 6 | 3 | 4 | What is Et in the UMAT code? How is it calculated, and where is it used? | C1 |
| 6 | 4 | 4 | Was geometric symmetry applied? If not, why? | C8 |
| 6 | 5 | **9** | Summarise the effect of strain rate and dislocation density on plasticity and stress distribution (I-section with loads, BCs and a stress contour). | C7 |
| 7 | 1 | 4 | Explain "Finer grains also enhance toughness, especially for pressure vessels like gas cylinders…". What is the relation between grain size and toughness? | C6 (C10) |
| 7 | 2 | 4 | What is the "material Jacobian matrix" in UMAT? How is it calculated, and where is it used? | C1 |
| 7 | 3 | 4 | How is heterogeneous microstructure accounted for in the FEM simulation? | C2 |
| 7 | 4 | 4 | Rank strain, strain rate and grain size by sensitivity on plastic deformation. | C5 |
| 7 | 5 | **9** | Explain the effect of mesh size and type on the sensitivity of grain size and strain rate on the observed plastic deformation. | C8 |
| 9 | 1 | 4 | Suggest an alternative ML model or approach for a microstructure-sensitive constitutive law. | C9 |
| 9 | 2 | 4 | How is the ML-derived law incorporated into the UMAT code? Explain with a flowchart. | C1 |
| 9 | 3 | 4 | How is heterogeneous microstructure accounted for in the FEM simulation? | C2 |
| 9 | 4 | 4 | Rank strain, strain rate and grain size by sensitivity on plastic deformation. | C5 |
| 9 | 5 | **9** | Explain the effect of mesh size and type on the sensitivity of grain size and strain rate. | C8 |
| 11 | 1 | 4 | Compare Taylor's equation for flow strength with σ = 1006.08·ε^0.1471·ε̇^0.0127·ρ^0.0213, and explain any differences. | C3 (C10) |
| 11 | 2 | 4 | How is the ML-derived law incorporated into the UMAT code? Explain with a flowchart. | C1 |
| 11 | 3 | 4 | How is heterogeneous microstructure accounted for in the FEM simulation? | C2 |
| 11 | 4 | 4 | Rank strain, strain rate and dislocation density by sensitivity on plastic deformation. | C5 |
| 11 | 5 | **9** | Explain the effect of mesh size and type on the sensitivity of dislocation density and strain rate. | C8 |
| 12 | 1 | 4 | Suggest an alternative ML model or approach for a microstructure-sensitive constitutive law. | C9 |
| 12 | 2 | 4 | How is the ML-derived law incorporated into the UMAT code? Explain with a flowchart. | C1 |
| 12 | 3 | 4 | How is heterogeneous microstructure accounted for in the FEM simulation? | C2 |
| 12 | 4 | 4 | The chosen yield strength is 300 MPa. Is it compatible with your quadratic ML equation (constant 428.5 + …)? If not, what is the effect on FEM? | C4 |
| 12 | 5 | **9** | Explain the effect of mesh size and type on the sensitivity of grain size and strain rate. | C8 |

That is **50 questions**: 40 of 4 points and 10 of 9 points.

---

## 3. The categories

### 3.1 Summary table

"Teams asked" counts each team once, by primary category. The number in brackets also counts teams where the category was secondary.

| Code | Category | Teams asked | Questions | Typical marks | The examiner's style |
|---|---|---:|---:|---|---|
| **C1** | User-material and FE numerics: Et, the material Jacobian, how an ML law goes into the user-material subroutine, flowcharts | **10 of 10** | 10 | 4 | The *same words* for every team: "What is it? How is it calculated? Where is it used in the FE scheme?" Later teams got "Explain with a flowchart". |
| **C2** | How heterogeneous microstructure is represented in FEM | **7** | 7 | 4 | The same one-line question for every team. It tests whether you know *how* the microstructure reaches the finite-element model. |
| **C8** | Mesh size, element type and symmetry | **7** | 7 | 4 (element, symmetry) or **9** (mesh sensitivity) | Either quotes a meshing sentence and asks for a schematic and an equation, or asks one generic 9-point question about mesh size and type. |
| **C3** | Choice and meaning of the constitutive law (Johnson–Cook, polynomial vs JC, comparison with Hall–Petch or Taylor) | 5 | 6 | 4 | Quotes the team's own fitted equation and asks *why this form*, or asks you to compare its exponents with a classical law. |
| **C7** | "Explain this figure or result: is it reasonable, and why is it counter-intuitive?" | 5 | 5 | **9** | Prints the team's own figure and points at what looks wrong. |
| **C5** | Ranking input features by their effect on plastic deformation | 4 | 4 | 4 | Identical wording: "Rank the following features, along with proper reasoning, according to its sensitivity on plastic deformation". |
| **C6** | "Explain this statement taken from your report" | 4 (6) | 4 | 4, once 9 | Quotes a sentence or an equation in quotation marks, then adds a challenge ("Why not nano-size grains?", "How did you measure it?"). |
| **C10** | Basic materials physics (dislocations, grain size, toughness) | 2 (6) | 2 | 4 | Textbook fundamentals, usually tied to the team's microstructure variable. "Explain with equations and/or a schematic." |
| **C4** | Whether a fitted equation agrees with a stated property, such as "yield strength 300 MPa" | 2 | 2 | 4 | Puts a number from the report next to the fitted equation and asks "Is it compatible? If not, what is the effect on the FEM?" |
| **C9** | Alternative ML models | 2 | 2 | 4 | Generic: "Suggest an alternative ML model or approach to develop a microstructure-sensitive constitutive law." |
| **C11** | Scope: "Is X included? If not, how did you claim Y?" | 1 (1) | 1 | 4 | Checks whether a claim in the report goes beyond what was modelled or measured. |

### 3.2 What each category looks like, in more detail

**C1. User-material and FE numerics (every team).** This is the single most certain question. The examiner used three versions:

1. "What is **Et** in the UMAT code? How is it calculated, and where is it used in the FE numerical scheme?" (Teams 1, 3, 4, 6.) Et is the tangent modulus, the slope of the stress–strain curve after yield.
2. "What is the **(material) Jacobian matrix** for plasticity? How is it calculated, and where is it used?" (Teams 2, 5, 7.) This is the same idea in 3D: the matrix ∂Δσ/∂Δε that the subroutine returns.
3. "How is the **ML-derived constitutive law incorporated** into the UMAT code? Explain it with a **flowchart**." (Teams 9, 11, 12.)

He wants three things: the definition, the formula, and its role in the global Newton–Raphson solution.

**C2. Heterogeneous microstructure in FEM (7 teams).** The wording never changed: "How is the heterogeneous microstructure accounted for within the FEM simulation?" A strong answer says honestly how the microstructure enters. It is either *explicit* (grains or pores meshed, or properties assigned element by element) or *homogenised* (averaged into the material law). It then says what is lost.

**C8. Mesh, element type and symmetry (7 teams).** Three forms:

- a meshing sentence from the report, to be explained with a schematic and an equation (Teams 1 and 2: tetrahedral against hexahedral elements);
- "Was geometric symmetry applied? If not, why?" (Team 6);
- the generic 9-point question: "Explain the effect of mesh size and type on the sensitivity of [microstructure variable] and strain rate on the observed plastic deformation" (Teams 7, 9, 11 and 12, word for word).

**C3. The constitutive law (5 teams).** He checks the *physics* of the law the team fitted:

- "Write and describe the Johnson–Cook model."
- "Why JC instead of a polynomial?"
- "What polynomial degree is needed?"
- He compares exponents with classical laws. Team 4's d^−0.044 is far from Hall–Petch's d^−0.5. Team 11's ρ^0.0213 is far from Taylor's ρ^0.5.

**C7. Explain this figure (5 teams, always 9 points).** He picks the figure that looks *most wrong*:

| Team | What he pointed at | The hidden problem |
|---|---|---|
| 1 | Almost uniform stress in a welded plate, where the HAZ should fail | The HAZ properties or boundary conditions were not represented; the contour saturates at yield |
| 2 | Stress rising with grain size | It violates Hall–Petch (smaller grains should be stronger) |
| 3 | Stress of order −10⁻¹⁵ against a strain of 300 | Numerical zero stress and an impossible strain: wrong units, element or output variable |
| 5 | Spiky, noisy stress–strain curves | Numerical noise or instability, not material behaviour |
| 6 | A stress contour on an I-section | Asked for a summary of physical trends with the contour as evidence |

The lesson: **he reads our figures looking for values that are physically odd.** We must be able to say what is odd in our own figures before he does.

**C5. Ranking (4 teams).** Identical wording each time. A full answer gives the ranking, the evidence (exponents, one-at-a-time changes) and the physical reason for each place.

**C6. A statement from the report (4 teams; 6 with C8 statements).** He quotes our sentence and adds a sharp follow-up. He targets *conclusions* ("the optimum grain size is 1 micron"; "finer grains enhance toughness") and asks for the evidence behind them.

**C10. Basic materials physics (2 teams; 6 as a secondary theme).** Dislocation density and plastic flow (Taylor), grain size and strength (Hall–Petch), grain size and toughness. These come up whenever the team's microstructure variable is grain size or dislocation density.

**C4. Fitted equation against a stated property (2 teams).** Teams 5 and 12 stated a yield strength of 300 MPa but fitted a polynomial whose constant term was about 429 MPa. He expects you to put ε = 0 into the equation and see the mismatch, then say what it does to the FEM results.

**C9. Alternative ML models (2 teams).** Generic. He expects named models (Gaussian process, random forest or gradient boosting, recurrent or physics-informed networks, symbolic regression, crystal-plasticity surrogates) with reasons.

**C11. Scope (1 team).** Team 3 claimed thermal efficiency without modelling temperature, and claimed an optimal grain size without measuring conductivity. He asked how. He checks claims against what was actually computed.

---

## 4. The pattern in the 9-point question

All ten 9-point questions are **Q5**, and all are about the team's **own report**. They ask for **judgement**, not recall. There are three kinds:

| Kind | Teams | Typical wording |
|---|---|---|
| **A. Explain a figure or result** | 1, 2, 3, 5, 6 | "Explain the plots / the observed effect. Is it reasonable? Why is it counter-intuitive?" |
| **B. Mesh size and type** | 7, 9, 11, 12 | "Explain the effect of mesh size and type on the sensitivity of [variable] and strain rate on the observed plastic deformation." |
| **C. Justify a conclusion and extend the framework** | 4 | "Justify this statement. Why not X? If X is wanted, how would you include it in your framework?" |

**What a full 9-point answer needs** (about 350–500 words, 20 minutes):

1. **Describe** what the figure or study shows: axes, units, the key numbers.
2. **State the physics you expect**, from textbook background (for example Hall–Petch, localisation, stress concentration).
3. **Compare** the two. Say plainly whether the result is reasonable.
4. **Explain the cause** of any oddity: boundary conditions, mesh, material law, units, numerical noise, missing physics.
5. **Give the evidence** from your own work (numbers, checks).
6. **Say what you would do** to fix or test it.
7. **Add a labelled sketch or flowchart**, described in words.
8. **End with a one-line conclusion.**

Students lose marks by describing the figure and stopping. The marks are in steps 3–6.

**For Team 8**, the mesh question (kind B) is especially likely because our report has a real mesh study (Figures 18–20) that shows a large, honest mesh effect. Kind A is likely for Figure 14 (three materials), Figure 15 (stress contour), Figure 12 (the very small porosity effect) or Figure 21 (residual strength). Kind C is possible for "CL > 30 mm" or "a lower estimate of the porosity effect".

---

## 5. The Part A template

Last year's Part A gave about 13 pages of reading on one engineering failure, then five questions. The five questions follow a template that can carry over to any new case study:

| Q | Type | What it asks for | Last year (LOCA) |
|---|---|---|---|
| (i) | **Microstructure → phenomenon** | The microstructural features that control the failure, with their **length scales**, the **models** for each scale and the **governing equations** | Features that control LOCA; how to include them in macroscale LOCA simulations |
| (ii) | **Must mechanism X be modelled?** | Whether a particular mechanism must be included, and how within a multiscale framework | Must phase transformation (α → β → α) be modelled during LOCA? How? |
| (iii) | **The multiscale FEM set-up** | Geometry, boundary conditions, the multiscale constitutive law and the key output variables | FEM of LOCA: geometry, BCs, constitutive law, outputs |
| (iv) | **ML for scale bridging** | The best ML model, and its minimum performance requirements in a safety-critical case | Best ML model for LOCA scale bridging and its minimum requirements |
| (v) | **Can modelling prevent the failure?** | Whether multiscale modelling can prevent the failure; if not, an alternative | Can LOCA be avoided with multiscale findings? If not, propose an alternative |

**Features of the template:**

- Each question is worth 5 points and is open-ended. He rewards **structure** (scales, models, equations, outputs) and **reasons**.
- The reading always contains the facts you need: temperatures, rates, phases, slip systems, a sample FE model and its results. Quote them.
- Question (i) always wants a **length-scale ladder** (atoms → dislocations → grains → RVE → component).
- Question (iv) always wants **numbers for "minimum performance"** (for example R² and RMSE against data scatter, extrapolation tests, physical consistency, uncertainty and speed).
- Question (v) wants an engineering judgement: modelling *predicts*; it does not *prevent*. Prevention needs design, materials, inspection and safety systems.

The full reusable framework, with last year's LOCA answers and our own domain as worked examples, is in [`03-part-a-framework.md`](03-part-a-framework.md).

---

## 6. What this means for Team 8 tomorrow

1. **A USERMAT question is almost certain** (10 of 10 teams). Be ready to explain the **consistent tangent** (`dsdePl` in the USERMAT interface, built as `DDSDDE` in `JCPRM` from the slope `HARD`), the **tangent modulus Et** and the **flowchart** from saved weights to Fortran to ANSYS. Say "USERMAT", and add one line: "UMAT is the Abaqus name for the same kind of subroutine".
2. **"How is heterogeneous microstructure represented?" is very likely** (7 of 10). Our honest answer: the pores are **not meshed**. Porosity enters **homogenised**, through density (φ = 1 − ρ/2700) and G in the USERMAT, and is uniform over the bracket in each run.
3. **The 9-point question will be about our own report.** The strongest candidates, in order:
   - the **mesh study** (halving the elements lowers the peak by 9.8 %, more than any porosity effect);
   - **Figure 14** (elastic 281.5 kN, EP 220.5 kN, JC-PINN peak 100.5 kN then falling);
   - the **porosity effect** (only 0.34 %, Figure 12);
   - **Figure 15** (the contour) or **Figure 21** and the critical flaw length.
4. **Expect him to quote our sentences.** The likely ones are:
   - the minus sign in [A − Bεⁿ];
   - "r = 0";
   - "E11 is total strain … treated as plastic strain";
   - "the Voigt upper bound … gives a lower estimate";
   - "we can give only a lower bound on critical length";
   - "uses no extra physics penalty".
5. **Expect a ranking question** (4 of 10). Use Figure 12 and the one-at-a-time numbers: strain and temperature first, then strain rate, then G, then density.
6. **A compatibility check is possible.** For example: the Workbench EP card yields at 251 MPa, while the JC-PINN starts at 136.06 MPa; or E = 65,279 MPa against the Workbench EX of 76,600 MPa.
7. **He looks for odd values in figures.** Ours are: a curve that falls from the first point; a peak force that then drops; a contour saturated at 136 MPa; high stress at the fixed faces; a 300 °C curve with no data; and a porosity effect of only 0.34 %. Know the honest explanation of each.
8. **State the limits without being asked**: the test is not blind; the data are simulations; the units are user-confirmed with no generator documentation; nothing is validated above 200 °C; nothing is experimentally validated.
9. **Manage the hour**: about 9 minutes for each 4-point answer and 20 minutes for the 9-point answer. Start each answer with a one-line direct answer, then the equation, then our numbers.
