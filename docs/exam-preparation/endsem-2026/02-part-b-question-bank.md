# Step 2 and Step 3. Predicted Part B questions for Team 8, with answers

**For:** Team 8, ME5127 end-semester examination, 3 December 2026.\
**What this is:** 50 questions that the examiner is likely to ask us in Part B, chosen from last year's trend ([`01-trend-analysis.md`](01-trend-analysis.md)) and from a line-by-line reading of our submitted report (*Team 8 Final Report*, 27 pages). Each question has a full answer in textbook style and a shorter answer sized for the exam.

**How to use it.**

1. Read the **Key idea** and the **Exam answer** of every High question first (about 25 questions).
2. Then read the **Explanation** of any answer you could not have written yourself.
3. Cover the exam answer and write your own in the time allowed: about 9 minutes for 4 marks and 20 minutes for 9 marks.

**Conventions.**

- Our user material is the **ANSYS USERMAT** (`umat/jc_pinn_usermat3d.F`), run in **ANSYS MAPDL 2024 R1**. UMAT is the Abaqus name for the same kind of subroutine. We used no Abaqus.
- Project numbers come with their source in brackets: `(numbers.json: Key)` means `report/numbers.json`; `(report p. N)` means our submitted report; other paths are repository files. `sensitivity_study_point.json` is in this folder; it was computed from the locked model by `scripts/exam_sensitivity.py` (prediction only, nothing retrained).
- **Background** marks general textbook material that is not our result.
- Where the repository and the report differ, the repository value is used and the report's value and page are given.

---

## Contents

**1. User material (USERMAT) and FE numerics** (asked of 10 of 10 teams last year)
- [Q1. The consistent tangent (material Jacobian) in our USERMAT](#q1) · 4 · High
- [Q2. Flowchart: from saved weights to Fortran to ANSYS](#q2) · 4 · High
- [Q3. The tangent modulus Et of our material and its sign](#q3) · 4 · High
- [Q4. The return-mapping algorithm, with a flowchart](#q4) · 9 · Medium
- [Q5. How the USERMAT was verified; verification vs validation](#q5) · 4 · Medium
- [Q6. How the slope HARD is obtained from a neural network](#q6) · 4 · Medium
- [Q7. USERMAT inputs, state variables and flags](#q7) · 4 · Low

**2. Heterogeneous microstructure (pores) in FEM** (7 teams)
- [Q8. How the pores are represented in the bracket model](#q8) · 4 · High
- [Q9. Why not mesh the pores? RVEs and homogenisation](#q9) · 4 · Medium
- [Q10. Porosity that varies from place to place](#q10) · 4 · Medium
- [Q11. Extending the framework to pore size, shape and location](#q11) · 9 · Low

**3. Mesh, element type, symmetry and boundary conditions** (7 teams)
- [Q12. The mesh study: localisation and regularisation](#q12) · 9 · High
- [Q13. Element types: SOLID186, SOLID185, PLANE183](#q13) · 4 · High
- [Q14. Why no symmetry plane?](#q14) · 4 · High
- [Q15. Boundary conditions and displacement control](#q15) · 4 · High

**4. Explain a figure or result** (5 teams, always 9 marks)
- [Q16. Figure 14: elastic, EP and JC-PINN brackets](#q16) · 9 · High
- [Q17. Figure 15: the stress contour](#q17) · 9 · Medium
- [Q18. Figure 13: curves at 300 °C and the collapsing 200 °C curve](#q18) · 4 · Medium
- [Q19. Figure 5: why Equation 1 misses case 60](#q19) · 4 · Medium

**5. The constitutive law** (5 teams)
- [Q20. Equation 1, term by term](#q20) · 4 · High
- [Q21. Why JC × network, not a polynomial, a plain MLP or Equation 1 alone?](#q21) · 4 · High
- [Q22. Why r = 0, and does porosity have no effect?](#q22) · 4 · High
- [Q23. Is it really a PINN when λ = 0?](#q23) · 4 · High
- [Q24. Equation 1 gives every condition the same curve shape](#q24) · 4 · Medium
- [Q25. Comparison with Hall–Petch and Taylor hardening](#q25) · 4 · Medium
- [Q26. Why the JC-PINN's constants differ from the calibrated ones](#q26) · 4 · Low

**6. Statements from our report** (4–6 teams)
- [Q27. Softening from the first point: physical or not?](#q27) · 9 · High
- [Q28. Total strain E11 treated as plastic strain](#q28) · 4 · High
- [Q29. The Voigt bound "gives a lower estimate"](#q29) · 4 · High
- [Q30. The JC-PINN structure and the 385 parameters](#q30) · 4 · High
- [Q31. The training recipe: Adam, L-BFGS, α = 1, Sobol points](#q31) · 4 · Medium
- [Q32. The split, the selection, the lock, and "not blind"](#q32) · 4 · High
- [Q33. The metrics, and whether R² is enough](#q33) · 4 · Medium
- [Q34. Why choose the JC-PINN when the MLP and the control did better?](#q34) · 4 · High
- [Q35. Flow stress held constant beyond ε = 0.0999](#q35) · 4 · Medium

**7. Ranking the inputs** (4 teams)
- [Q36. Rank strain, strain rate, temperature, density and G](#q36) · 4 · High
- [Q37. The 0.34 % porosity effect: counter-intuitive?](#q37) · 9 · High

**8. A fitted equation against a stated property** (2 teams)
- [Q38. EP card (251 MPa, 76,600 MPa) against the JC-PINN (136 MPa, 65,279 MPa)](#q38) · 4 · Medium
- [Q39. Is A = 148.77 MPa the yield strength?](#q39) · 4 · Medium

**9. Critical flaw length** (from our report, Chapter 5)
- [Q40. The critical-flaw-length assessment, and why "CL > 30 mm" is a bound](#q40) · 9 · High
- [Q41. Why not a_c = (1/π)(K_IC/Yσ)²?](#q41) · 4 · Medium

**10. Alternative ML models** (2 teams)
- [Q42. An alternative ML model or approach](#q42) · 4 · Medium
- [Q43. Uncertainty for a safety-critical part](#q43) · 4 · Low

**11. Basic materials physics** (2 teams directly, 6 as a theme)
- [Q44. Dislocations and plastic deformation](#q44) · 4 · Medium
- [Q45. Why porosity lowers stiffness and strength](#q45) · 4 · Medium
- [Q46. Temperature and strain-rate effects on flow stress](#q46) · 4 · Medium
- [Q47. LPBF defects, grain size and fracture toughness](#q47) · 4 · Medium

**12. Scope, limits and framing** (1 team, and our report's Chapter 7)
- [Q48. Is temperature variation included in the bracket analysis?](#q48) · 4 · Medium
- [Q49. The main limits of our study](#q49) · 4 · High
- [Q50. Why is the project "multiscale"?](#q50) · 4 · High

**Checks:** [Coverage check](#coverage-check) · [Numbers check](#numbers-check)

---

# 1. User material (USERMAT) and FE numerics

Every one of the ten teams last year was asked one of these: "What is Et in the UMAT code?", "What is the material Jacobian matrix?" or "How is the ML-derived law put into the UMAT? Explain with a flowchart."

<a id="q1"></a>
### Q1. What is the consistent tangent (material Jacobian) in our ANSYS USERMAT, how is it calculated, and where does ANSYS use it?  [4 marks · Likelihood: High]
Why it may be asked: asked of 7 of 10 teams last year as "Et" or "the Jacobian"; our report says the USERMAT has "a consistent tangent" (report p. 9) and that it was checked by finite differences (report p. 20).

**Key idea.** The consistent tangent is the matrix that tells ANSYS how much the stress changes when the strain increment changes a little: ∂Δσ/∂Δε. Our USERMAT returns it in the output array `dsdePl`. The core routine `JCPRM` builds it (as `DDSDDE`) from the trial stress and the slope `HARD` = dσ_y/dε̄_p of the JC-PINN flow curve. ANSYS uses it to build the global stiffness matrix for its Newton–Raphson iterations.

**Explanation.**

1. **The general concept.** A nonlinear finite-element (FE) solver must find displacements that put every node in equilibrium. It does this by Newton–Raphson iteration: guess, compute the out-of-balance force, correct, repeat. Each correction needs a **stiffness matrix**. That matrix is built from the **material tangent** D = ∂σ/∂ε at every integration point (a sampling point inside an element where the material law is evaluated). For an elastic material, D is just the elasticity matrix. After yield it must include plasticity. If D is the *exact* derivative of the stress-update algorithm that the code actually uses, it is called the **consistent (or algorithmic) tangent**. With it, Newton–Raphson converges **quadratically** (the error roughly squares each iteration).
2. **The equation.** For J2 (von Mises) plasticity with radial return:

   C_alg = K **I**⊗**I** + 2Gθ 𝕀_dev + [3GH/(3G + H) − 3Gθ] **f**⊗**f**, with θ = σ_y/q_tr and **f** = **s**_tr/q_tr.

   - K: bulk modulus (MPa); G: shear modulus (MPa).
   - H = dσ_y/dε̄_p: slope of the flow curve, the "hardening modulus" (MPa). Ours is negative (softening).
   - q_tr: von Mises stress of the trial (elastic-guess) state (MPa); **s**_tr: its deviatoric part (MPa).
   - σ_y: the flow stress after the update (MPa).
   - **I**: identity; 𝕀_dev: the operator that keeps only the deviatoric (shape-changing) part.

   In a uniaxial test this matrix collapses to one number, the **tangent modulus** Et = EH/(E + H) (see Q3).
3. **How it works, step by step.**
   1. If the step stays elastic, return the elastic matrix (entries λ_L, 2G + λ_L and G).
   2. If the step is plastic, first do the radial return (Q4). This gives σ_y, q_tr and **f**.
   3. Compute θ = σ_y/q_tr. In the code: `EFFG` = Gθ, `EFFLAM` = K − ⅔Gθ, and `EFFHRD` = 3G·HARD/(3G + HARD) − 3Gθ.
   4. Fill the matrix with `EFFG` and `EFFLAM`, then add `EFFHRD`·**f**⊗**f**.
4. **In our project.**
   - Code: the "consistent tangent" block of `JCPRM` in `umat/templates/jc_pinn_core.f.in`. The ANSYS wrapper passes the array `dsdePl` into `JCPRM` (`umat/templates/ansys_usermat3d.F.in`).
   - `HARD` comes from `JCPFLW`/`JCPSIG`, which differentiate the JC-PINN analytically (Q6).
   - Check: the tangent agrees with finite differences to a relative error of 1e-10 (numbers.json: VerTangentErr; report p. 20).
   - Where ANSYS uses it: in the global tangent stiffness K_t = Σ∫**B**ᵀ C_alg **B** dV, solved as K_t Δ**u** = **R** at every iteration (**B** links strains to nodal displacements; **R** is the out-of-balance force).

**Worked number.** At the study point (100 °C, 10⁻⁴ s⁻¹, φ = 4 %, G = 24541 MPa, ν = 0.33): E = 2G(1 + ν) = 65,279 MPa and 3G = 73,623 MPa. At ε̄_p = 0.05 the slope is H = −578.5 MPa (sensitivity_study_point.json). So 3GH/(3G + H) = 73,623 × (−578.5)/(73,623 − 578.5) = **−583.1 MPa**. It is negative, so the material softens, but 3G + H is still large and positive.

**Exam answer: write this.**
1. The consistent tangent (material Jacobian) is C_alg = ∂Δσ/∂Δε, the exact derivative of our discrete stress update. "Et" is its one-dimensional version, Et = EH/(E + H).
2. Our ANSYS USERMAT returns it in `dsdePl`. ANSYS's USERMAT plays the same role as the Abaqus UMAT, whose array is called DDSDDE.
3. Formula (J2 radial return): C_alg = K I⊗I + 2Gθ I_dev + [3GH/(3G+H) − 3Gθ] f⊗f, with θ = σ_y/q_tr and f = s_tr/q_tr.
4. H = HARD = dσ_y/dε̄_p is computed analytically from the JC-PINN by the chain rule through Equation 1 and both tanh layers.
5. In an elastic step the routine returns the elastic matrix instead.
6. ANSYS assembles it into the global stiffness K_t = Σ∫BᵀC_alg B dV and solves K_t Δu = R in each Newton–Raphson iteration.
7. The tangent controls only the *speed* of convergence (quadratic when consistent). The stress itself comes from the return mapping.
8. Verified against finite differences to 1e-10 (report p. 20).

**Common mistakes / what the examiner looks for.**
- Saying the tangent *computes* the stress. It does not; the return mapping does.
- Writing the elastic matrix or the secant slope. After yield the tangent must include H.
- Forgetting that our H is negative. Say so, and say that 3G + H > 0.
- He wants all three parts: **what**, **how calculated**, **where used**.

**Likely follow-up.**
- *What happens if you return the elastic matrix instead?* If Newton converges, it reaches the same answer, but slowly (linear convergence), with more iterations and possible failure.
- *Why "consistent" and not the continuum tangent?* The continuum tangent ignores the finite size of the step (θ = 1), so quadratic convergence is lost for large increments.

---

<a id="q2"></a>
### Q2. How was the JC-PINN put into the ANSYS USERMAT? Explain with a flowchart from the saved weights to Fortran to ANSYS.  [4 marks · Likelihood: High]
Why it may be asked: asked of Teams 9, 11 and 12 word for word ("How is the ML-derived constitutive law incorporated into the UMAT code? Explain it with a flow-chart"); our report describes the route in one paragraph (report p. 7 and p. 9).

**Key idea.** We did not refit anything for ANSYS. A Python script reads the locked weights and constants from `equation.json` and writes them into a Fortran template. The result, `umat/jc_pinn_usermat3d.F`, computes exactly the same flow stress as the Python model. It was compiled into a library that ANSYS loads, checked on one element, and then used for the bracket.

**Explanation.**

1. **The general concept.** An FE program has built-in materials. A **user material** is a subroutine that you write and link to the solver, so that it can use your own stress–strain law. At every integration point and every iteration, the solver calls it with the strain increment. It must return the new stress, the tangent matrix and any updated state variables.
2. **The equation it carries.** The flow stress is the locked JC-PINN:

   σ_y = exp( (1/5) Σ_k [ln σ_JC,k + δ_k] ),   k = 1…5 ensemble members,

   where σ_JC is Equation 1 and δ_k is the output of member k's 5–16–16–1 tanh network.
3. **How it works: the flowchart.**

```
 Locked model                      Code generation                  Checks before ANSYS
 reports/jc_pinn_20261107/         scripts/write_umat.py            scripts/verify_umat.py (gfortran)
 equation.json  ──(SHA-256 lock)─► fills umat/templates/*.in  ───►  2,000 points: stress 2e-15
 5 members: W1,b1,W2,b2,w3,b3,     → umat/jc_pinn_usermat3d.F        slope 3e-9, tangent 1e-10
 7 constants each, scalers                                           flags, plastic strain
                                                                            │
                                                                            ▼
 Bracket analyses  ◄── single-element test ◄── MAPDL input  ◄──  Build library
 SOLID186, 7,304       SOLID185, ε11 = 0.12     TB,USER (7 consts)   ifx 2026.2 + VS 2019
 elements (5 mm)       240 substeps,            TB,STATE (4 vars)    → usermatLib.dll
                       1.2e-5 MPa               OUTRES,SVAR,ALL      ANS_USER_PATH set

 Inside ANSYS, every integration point, every iteration:
 usermat3d(stress, dStrain, ustatev, ...) ─► JCPRM: trial stress, yield check
     ─► JCPFLW / JCPSIG: Equation 1 × exp(δ) for 5 members, geometric mean → σ_y and HARD
     ─► radial return (safeguarded Newton) ─► new stress, dsdePl (tangent), ustatev
     ─► back to ANSYS: assemble K_t, check equilibrium; keycut = 1 asks ANSYS to cut the step
```

4. **In our project.**
   - The template has three routines: `JCPRM` (stress update and tangent), `JCPFLW` (strain range and flags) and `JCPSIG` (the five networks and Equation 1) (`umat/README.md`).
   - Offline, the Fortran flow stress matches the Python model to 2e-15 at 2,000 points (numbers.json: VerStressErr, VerFlowPoints; report p. 20).
   - In MAPDL 2024 R1, one SOLID185 element pulled to a strain of 0.12 matched the offline result to 1.2e-5 MPa over 240 substeps (numbers.json: SeMaxDiff, SePoints; report p. 20).

**Worked number.** The routine evaluates 5 networks of 385 parameters each, plus 5 × 7 constants: 5 × (385 + 7) = **1,960** numbers written into the Fortran file (numbers.json: Params; `docs/spec.md` §4).

**Exam answer: write this.**
1. Train and select the JC-PINN in Python; lock `equation.json` (weights, constants, scalers) with a SHA-256 hash.
2. `scripts/write_umat.py` writes these numbers into a Fortran template → `jc_pinn_usermat3d.F` (no refit).
3. Verify offline with gfortran: flow stress 2e-15, slope 3e-9, tangent 1e-10.
4. Compile with ifx into `usermatLib.dll`; set `ANS_USER_PATH`; call it with `TB,USER` (T, rate, ρ, G, ν …) and `TB,STATE` (4 state variables).
5. In each call: trial stress → JC-PINN flow stress σ_y and slope H → radial return → new stress, tangent `dsdePl`, state variables.
6. Single-element test in MAPDL 2024 R1: 1.2e-5 MPa over 240 substeps; then the bracket (7,304 SOLID186).
(Draw the flowchart above as boxes and arrows.) UMAT is the Abaqus equivalent; we used ANSYS only.

**Common mistakes / what the examiner looks for.**
- A flowchart with no checks in it. He wants to see how you know the Fortran equals the Python.
- Forgetting the tangent and the state variables; the subroutine returns three things, not only stress.
- Saying the network is "retrained in ANSYS". The weights are frozen.

**Likely follow-up.**
- *Why not call Python from ANSYS?* The subroutine is called millions of times; compiled Fortran with 1,960 fixed numbers is fast and has no external dependency.
- *How does ANSYS find your code?* Through the `usermatLib.dll` library and the `ANS_USER_PATH` variable.

---

<a id="q3"></a>
### Q3. What is the tangent modulus Et of our material, what sign does it have, and why does a negative slope not stop the USERMAT from working?  [4 marks · Likelihood: High]
Why it may be asked: Teams 1, 3, 4 and 6 were asked "What is Et in the UMAT code?". Our curves all soften (report p. 14), so our Et is negative, which invites a follow-up.

**Key idea.** Et is the slope of the stress–strain curve after yield, measured against total strain. For our softening material it is **negative**: about −1,106 MPa at first yield and −584 MPa at ε̄_p = 0.05 at the study point. The local stress update still works because what it divides by is 3G + H, and 3G (73,623 MPa) is far larger than |H|.

**Explanation.**

1. **The general concept.** In a uniaxial test, the elastic slope is E. After yield the curve becomes flatter; its slope is the **tangent modulus Et**. It is the one-dimensional version of the material Jacobian (Q1).
2. **The equation.** The total strain is split into elastic and plastic parts: dε = dσ/E + dε_p. The flow stress changes as dσ = H dε_p, where H is the **plastic (hardening) modulus**. Eliminate dε_p:

   Et = dσ/dε = E·H/(E + H)

   - E: Young's modulus (MPa); H = dσ_y/dε̄_p (MPa); Et (MPa).
   - H > 0: hardening, 0 < Et < E. H = 0: perfectly plastic, Et = 0. **H < 0: softening, Et < 0.**
3. **How it works.**
   - In 3D, the USERMAT computes the full matrix (Q1), not a single Et. The uniaxial Et is what that matrix gives in a tension test.
   - The local stress update solves g(Δp) = q_tr − 3GΔp − σ_y(p + Δp) = 0 by Newton. The derivative is −(3G + H). As long as **3G + H > 0**, the local equation has a unique, well-behaved root.
   - The code checks this: error code 3 means 3G + H ≤ 0 (`jc_pinn_core.f.in`).
4. **In our project.**
   - At the study point, E = 65,279 MPa, 3G = 73,623 MPa (sensitivity_study_point.json).
   - H = −1,087 MPa at ε̄_p = 0.0002, −578.5 at 0.05 and −443 at 0.0999 (sensitivity_study_point.json).
   - So 3G + H ≥ 72,500 MPa > 0 everywhere: the local solve is safe.
   - But a negative global tangent means the *structure* can soften and **localise**: its strain concentrates in a narrow band. That is why the bracket force peaks and falls (Figure 14) and why the results depend on the mesh (Q12).

**Worked number.** At ε̄_p = 0.05: Et = 65,279 × (−578.5)/(65,279 − 578.5) = **−583.7 MPa** (sensitivity_study_point.json). Over the whole curve the average slope is (75.41 − 136.06)/(0.0999 − 0.0002) = **−608 MPa**.

**Exam answer: write this.**
1. Et is the slope dσ/dε of the stress–total-strain curve after yield: Et = EH/(E + H), where H = dσ_y/dε̄_p.
2. In 3D it is the material Jacobian (consistent tangent) returned in `dsdePl`; ANSYS uses it in the global stiffness matrix for Newton–Raphson.
3. Our flow curve softens, so H < 0 and Et < 0. At the study point, H ≈ −579 MPa at ε̄_p = 0.05, giving Et ≈ −584 MPa (E = 65,279 MPa).
4. H is computed analytically from the JC-PINN (chain rule through Equation 1 and the tanh layers).
5. The local return mapping divides by 3G + H = 73,623 − 579 > 0, so it stays well posed.
6. But globally a negative tangent lets strain localise (concentrate in a narrow band). So the bracket force peaks at 100.5 kN and falls, and the post-peak result depends on the mesh.

**Common mistakes / what the examiner looks for.**
- Calling Et the same as H. Et is against total strain; H is against plastic strain.
- Claiming "negative Et is impossible". It is allowed for a softening material, but it has consequences.
- Using 2G + H instead of 3G + H.

**Likely follow-up.**
- *What would happen if 3G + H became negative?* The local equation could lose its unique root; the code returns error 3 and asks ANSYS to cut the step.
- *Is Et ever used directly in your code?* No; the 3D matrix is used. Et is its uniaxial value.

---

<a id="q4"></a>
### Q4. Explain the stress-update (return-mapping) algorithm in your USERMAT with a flowchart, and derive the equation it solves.  [9 marks · Likelihood: Medium]
Why it may be asked: the USERMAT is our most technical contribution (report pp. 7, 9, 20), and the examiner asked every team about the user-material subroutine; a 9-mark version is possible if he wants depth.

**Key idea.** For each integration point, the USERMAT first assumes the strain increment is elastic (the **trial** state). If the trial von Mises stress exceeds the JC-PINN flow stress, it brings the stress back to the yield surface along a straight line in deviatoric stress space (**radial return**). The size of the plastic step Δp comes from one scalar equation, q_tr − 3GΔp − σ_y(p + Δp) = 0, solved by a safeguarded Newton method.

**Explanation.**

1. **The general concept.** Plasticity is path dependent, so the solver integrates the material law **one increment at a time**. The standard method for von Mises (J2) plasticity is the **elastic predictor–plastic corrector**, also called **return mapping**. It is a backward-Euler method: the flow direction is taken at the end of the step, which makes it stable for large steps.
2. **The equations.**
   - Trial stress: **σ**_tr = **σ**_n + **C**ᵉ : Δ**ε** (C^e: elasticity matrix). Deviator **s**_tr, von Mises stress q_tr = √(3/2 **s**_tr : **s**_tr).
   - Yield check: f = q_tr − σ_y(p_n) ≤ 0 → elastic.
   - Flow rule (associated, J2): Δ**ε**_p = Δp · (3/2) **s**_tr/q_tr. The plastic strain is deviatoric, so the volume does not change.
   - Correction: **s**_new = **s**_tr − 2GΔ**ε**_p = (1 − 3GΔp/q_tr) **s**_tr, so q_new = q_tr − 3GΔp.
   - Consistency (stay on the yield surface): q_new = σ_y(p_n + Δp). This gives the **scalar residual**

     **g(Δp) = q_tr − 3GΔp − σ_y(p_n + Δp) = 0.**

   - Newton update: g′ = −(3G + H), so Δp ← Δp + g/(3G + H).
   - Symbols: p = equivalent plastic strain (EQPS); G = shear modulus (MPa); H = dσ_y/dp (MPa).
3. **How it works: the flowchart for one call.**

```
 Start: σ_n, p_n (EQPS), Δε from ANSYS
   │
   ▼
 Trial stress σ_tr = σ_n + C^e Δε  →  q_tr (von Mises)
   │
   ▼
 σ_y0 = JC-PINN flow stress at p_n ──► q_tr ≤ (1 + 1e-10) σ_y0 ? ──yes──► elastic: σ = σ_tr, tangent = C^e ──► return
   │ no
   ▼
 Bracket Δp in [0, q_tr/3G]; loop (max 50):
   σ_y, H = JC-PINN at p_n + Δp
   g = q_tr − 3GΔp − σ_y ;  converged if |g| ≤ 1e-12 σ_y
   Newton step Δp + g/(3G + H); if it leaves the bracket or 3G + H ≤ 0 → bisection
   │                                   │ not converged after 50
   ▼                                   ▼
 s_new = (σ_y/q_tr) s_tr ; σ = s_new + p_h I        keycut = 1 → ANSYS halves the substep
 p = p_n + Δp ; consistent tangent dsdePl (Q1)
 state variables: EQPS, σ_y, range flag, iterations
   │
   ▼
 Return to ANSYS
```

4. **In our project.**
   - The algorithm is `JCPRM` in `umat/templates/jc_pinn_core.f.in`: tolerance 1e-10 for the yield check, 1e-12 for Newton, at most 50 iterations, bracket [0, q_tr/3G], bisection fallback, `keycut = 1` on failure.
   - The flow stress below ε̄_p = 0.0002 is held at its value there (the initial yield, 136.06 MPa at the study point) and above 0.0999 at its value there, with flag 1 (`umat/README.md`; numbers.json: ClStudyFlowStress).
   - Verified: the single-element stress stays on the flow curve and does not depend on the increment size (spread about 1e-12 MPa) (`umat/README.md`; numbers.json: VerIncSpread).

**Worked number (illustrative values, not a project result).** G = 24541 MPa, a linear slope H = −600 MPa, σ_y(p_n) = 120 MPa and q_tr = 150 MPa. Then Δp = (150 − 120)/(73,623 − 600) = 4.108 × 10⁻⁴, and q_new = 150 − 73,623 × 4.108 × 10⁻⁴ = 119.75 MPa = 120 − 600 × 4.108 × 10⁻⁴. ✓ (complete-study-guide.md, P10).

**Exam answer: write this.** (about 400 words)

Our ANSYS USERMAT integrates small-strain J2 plasticity whose flow stress σ_y(p) is the locked JC-PINN. ANSYS calls it at each integration point with the old stress σ_n, the old equivalent plastic strain p_n and the strain increment Δε.

*Step 1, elastic predictor.* Assume the step is elastic: σ_tr = σ_n + C^e Δε, where C^e uses G and the assumed ν = 0.33. Compute the deviator s_tr and q_tr = √(3/2 s_tr:s_tr).

*Step 2, yield check.* Evaluate the JC-PINN at p_n (Equation 1 × exp δ, five members, geometric mean). If q_tr ≤ σ_y(p_n), the step is elastic: return σ_tr and the elastic matrix.

*Step 3, plastic corrector.* Otherwise use the associated flow rule Δε_p = (3/2)Δp s_tr/q_tr. Subtracting the elastic correction gives s_new = (1 − 3GΔp/q_tr) s_tr, so q_new = q_tr − 3GΔp. The stress returns radially, and the hydrostatic stress is unchanged.

*Step 4, consistency.* The new state must lie on the yield surface: q_tr − 3GΔp − σ_y(p_n + Δp) = 0. This is one scalar equation for Δp.

*Step 5, safeguarded Newton.* Δp ← Δp + g/(3G + H), where H = dσ_y/dp comes analytically from the network. The root is kept inside [0, q_tr/3G]. If a Newton step leaves it, or 3G + H ≤ 0, the code bisects. If there is no convergence in 50 iterations, `keycut = 1` makes ANSYS halve the substep.

*Step 6, update and tangent.* s_new = (σ_y/q_tr) s_tr; p = p_n + Δp. Return the consistent tangent (Q1) in `dsdePl`, and the state variables (EQPS, flow stress, range flag, iterations).

*Sketch (describe in words):* a circle in the deviatoric plane is the yield surface; the trial point lies outside it; an arrow goes straight back towards the centre to the circle. Because the material softens, the circle shrinks slightly as p grows.

*Evidence.* The Fortran flow stress equals the Python model to 2e-15; the tangent equals finite differences to 1e-10; one SOLID185 element in MAPDL 2024 R1 matches the offline result to 1.2e-5 MPa over 240 substeps.

*Conclusion.* Return mapping turns our scalar flow curve into a 3D material law that ANSYS can use. Our H is negative, but 3G + H > 0, so each local solve is well posed; the global problem can still localise (Q12).

**Common mistakes / what the examiner looks for.**
- Writing 2G instead of 3G. The 3/2 in the flow rule times 2G gives 3G.
- Forgetting the yield check (an elastic step must not be corrected).
- No mention of what happens when Newton fails.
- No sketch. He asks for flowcharts often; draw one.

**Likely follow-up.**
- *Why is the return "radial"?* For J2 with associated flow, the plastic flow is along the deviator itself, so the corrected deviator is parallel to the trial deviator.
- *Does a smaller load step fix mesh dependence?* No. It helps the local and global convergence, but mesh dependence comes from the missing length scale.

---

<a id="q5"></a>
### Q5. How did you verify the USERMAT, and what is the difference between verification and validation?  [4 marks · Likelihood: Medium]
Why it may be asked: our report gives several very small numbers (2e-15, 1e-10, 1.2e-5 MPa; report p. 20) and the examiner may test whether we understand what they prove.

**Key idea.** We checked the code in two stages. Offline, the Fortran flow stress, slope and tangent match the Python model to 2e-15, 3e-9 and 1e-10. Inside ANSYS, one element matches the offline result to 1.2e-5 MPa. This is **verification**: the code solves our model correctly. It is not **validation**: nothing shows that the model matches real AlSi10Mg.

**Explanation.**

1. **The general concept.**
   - **Verification** asks: *are we solving the equations right?* (Is the code a correct implementation of the model?)
   - **Validation** asks: *are we solving the right equations?* (Does the model agree with real experiments?)
2. **The equation of a check.** Relative error = |x_code − x_reference| / |x_reference|. A finite-difference check of a slope compares the analytic H with [σ(p + h) − σ(p − h)]/(2h).
3. **How it works.**
   - Compare the Fortran with an independent reference at many points.
   - Check derivatives by finite differences.
   - Run a simple case (one element, uniaxial) where the answer is known.
   - Check that the answer does not depend on the step size.
4. **In our project.**

| Check | Result | Source |
|---|---|---|
| Flow stress, Fortran vs Python, 2,000 points | 2e-15 (relative) | numbers.json: VerStressErr, VerFlowPoints |
| Slope H vs finite differences | 3e-9 | numbers.json: VerSlopeErr |
| Consistent tangent vs finite differences | 1e-10 | numbers.json: VerTangentErr |
| Increment-size independence | about 1e-12 MPa | numbers.json: VerIncSpread |
| Range flags | all 5 flag cases correct | numbers.json: VerFlagChecks |
| MAPDL 2024 R1, one SOLID185 element to ε₁₁ = 0.12 | 1.2e-5 MPa over 240 substeps; final 75.41 MPa at EQPS 0.1188 | numbers.json: SeMaxDiff, SePoints, SeSFinal, SeEqpsFinal |
| NumPy re-implementation of the JC-PINN vs PyTorch | 3.4e-13 MPa | numbers.json: NumpyTorchErr |

   The 1.2e-5 MPa difference comes from the rounding of the 8-digit CSV output, not from the physics (complete-study-guide.md §35.2).

**Exam answer: write this.**
1. Verification = the code solves the model correctly; validation = the model agrees with reality.
2. Offline (gfortran driver, `scripts/verify_umat.py`): the Fortran flow stress equals the Python JC-PINN at 2,000 points to 2e-15; the analytic slope and the consistent tangent agree with finite differences to 3e-9 and 1e-10; the range flags work.
3. Single-element test in MAPDL 2024 R1: one SOLID185 cube pulled to ε₁₁ = 0.12 at the study point; the stress matched the offline result to 1.2e-5 MPa at all 240 substeps.
4. The bracket then ran with 0 errors.
5. These prove our *implementation*. They do not prove the material is right: the data are simulations, and nothing is experimentally validated.

**Common mistakes / what the examiner looks for.**
- Saying "validated in ANSYS". It is verified.
- Not explaining why the ANSYS error is 1.2e-5 and not 1e-15 (CSV rounding).

**Likely follow-up.**
- *What would validation need?* Coupon tests at the data's temperatures, rates and porosities, and a bracket test with a measured force–displacement curve.
- *Why a single element first?* Its answer is known (uniaxial stress on the flow curve), so any error is a code or build error.

---

<a id="q6"></a>
### Q6. How does the USERMAT get the slope HARD = dσ_y/dε̄_p from a neural network?  [4 marks · Likelihood: Medium]
Why it may be asked: the tangent needs H (Q1), and examiners often ask how you differentiate an ML model; our report says the slope was checked by finite differences to 3e-9 (report p. 20).

**Key idea.** The slope is computed **analytically** with the chain rule, in the same Fortran routine that computes the stress. For each member, d ln σ/dp = (derivative of ln of Equation 1's strain term) + (derivative of δ through both tanh layers). The ensemble slope is the stress times the average of these.

**Explanation.**

1. **The general concept.** A neural network is a chain of simple functions (multiply, add, tanh). Each has a known derivative, so the derivative of the whole network is found by the **chain rule**. This is what automatic differentiation does in PyTorch; in Fortran we wrote it out by hand.
2. **The equations.** For member k, σ_k = σ_JC,k · exp(δ_k), so ln σ_k = ln σ_JC,k + δ_k and

   d ln σ_k/dp = −nBpⁿ⁻¹/(A − Bpⁿ) + dδ_k/dp.

   - The first term is from Equation 1's strain factor [A − Bpⁿ]; the other factors do not depend on p.
   - The second term uses tanh′(x) = 1 − tanh²(x) through both hidden layers, and the input scale 1/s_E11 from the standardisation z = (x − μ)/s.
   - Ensemble (geometric mean): H = dσ̂/dp = σ̂ · (1/5) Σ_k d ln σ_k/dp.
3. **How it works.**
   1. Forward pass: compute h₁ = tanh(W₁z + b₁), h₂ = tanh(W₂h₁ + b₂), δ = w₃·h₂ + b₃.
   2. At the same time carry the derivative: d₁ = (1 − h₁²)·W₁[:, strain]/s_E11; d₂ = (1 − h₂²)·(W₂d₁); dδ/dp = w₃·d₂.
   3. Add the Equation 1 term, average over members, multiply by σ̂.
4. **In our project.** `JCPSIG` in `umat/templates/jc_pinn_core.f.in` does exactly this (variables `D1`, `D2`, `DDL`, `DLB`, `SUMD`). Outside the data strain range (below 0.0002 or above 0.0999) the flow stress is held flat, so H is set to 0 there (`JCPFLW`). The analytic slope matches finite differences to 3e-9 (numbers.json: VerSlopeErr).

**Worked number.** At the study point H = −1,087 MPa at ε̄_p = 0.0002 and −443 MPa at 0.0999 (sensitivity_study_point.json): the softening slows down along the curve.

**Exam answer: write this.**
1. The JC-PINN is σ̂ = exp(mean_k[ln σ_JC,k + δ_k]), a chain of simple functions, so its derivative follows from the chain rule.
2. For each member: d ln σ_k/dp = −nBpⁿ⁻¹/(A − Bpⁿ) + dδ_k/dp.
3. dδ/dp is carried through both tanh layers with tanh′ = 1 − tanh² and the input scaling 1/s_E11.
4. Ensemble: H = σ̂ · (1/5)Σ_k d ln σ_k/dp.
5. It is computed in the same Fortran routine as the stress (`JCPSIG`), so it costs little.
6. Checked against finite differences: 3e-9. H = 0 where the curve is held flat outside 0.0002–0.0999.

**Common mistakes / what the examiner looks for.**
- Saying "we used finite differences inside ANSYS". We used them only to *check* the analytic slope.
- Forgetting the input standardisation factor 1/s.

**Likely follow-up.**
- *Why tanh and not ReLU?* tanh is smooth, so H and the tangent are continuous; ReLU would give a kinked flow curve and a jumping tangent.
- *Could you use automatic differentiation instead?* In Python, yes (PyTorch autograd). In Fortran, writing the chain rule by hand is simpler and exact.

---

<a id="q7"></a>
### Q7. What goes into the USERMAT (TB,USER constants) and what comes out (state variables and range flags)? Why is the strain rate a fixed constant?  [4 marks · Likelihood: Low]
Why it may be asked: a practical "how did you use it in ANSYS?" question; our report mentions the out-of-range checks (report p. 20) and the flagged elements (report p. 26).

**Key idea.** We give the USERMAT seven constants: temperature, strain rate, density, G, Poisson's ratio, a temperature switch and an optional elastic G. It stores four state variables per integration point: the equivalent plastic strain, the current flow stress, a range flag and the Newton iteration count. The strain rate is fixed because, in the data, each case has one prescribed rate.

**Explanation.**

1. **The general concept.** A user material receives **material constants** (fixed numbers from the input file) and keeps **state variables** (numbers that evolve with the history, stored per integration point between calls).
2. **The equations.** E = 2G(1 + ν); φ = 1 − ρ/2700 (decision D2).
3. **How it works.**

| TB,USER constant | Meaning |
|---|---|
| 1 | T (°C), used when constant 6 = 0 |
| 2 | strain rate (s⁻¹), a fixed condition |
| 3 | density (kg/m³); 2592 at the 4 % study point |
| 4 | G (MPa): model input and, by default, the elastic shear modulus |
| 5 | ν, assumed 0.33 (not in the data) |
| 6 | 0 = T from constant 1; 1 = T from the analysis |
| 7 | optional elastic G (0 = use constant 4) |

| State variable | Meaning |
|---|---|
| SVAR1 | equivalent plastic strain (EQPS) |
| SVAR2 | current flow stress (MPa) |
| SVAR3 | range flag (sum of bits): 1 = EQPS above 0.0999; 2 = T, rate, ρ or G outside the data; 4 = 200 < T ≤ 300 °C |
| SVAR4 | Newton iterations in the last increment |

4. **In our project.** `TBDATA,1,100,1.0E-4,2592,24541,0.33,0` is the study point (`umat/README.md`). Out-of-range conditions are **flagged, not clamped** (decision U3), so extrapolation is visible in the results. At 2 mm, 102 of 7,304 bracket elements carried flag 1 (numbers.json: BrUsermatFlagged).

**Worked number.** E = 2 × 24541 × 1.33 = **65,279 MPa** at the study point (complete-study-guide.md §31.2).

**Exam answer: write this.**
1. Inputs (TB,USER): T, strain rate, density, G, ν (assumed 0.33), a switch to take T from the analysis, and an optional elastic G.
2. Elasticity from G and ν: E = 2G(1 + ν) = 65,279 MPa at the study point.
3. State variables (TB,STATE, 4): EQPS, flow stress, range flag, Newton iterations; saved with `OUTRES,SVAR,ALL`.
4. Flags: 1 = strain beyond 0.0999 (flow stress held flat), 2 = input outside the data, 4 = 200–300 °C (no data). Flagged, not clamped.
5. The rate is fixed because each simulation in the data had one prescribed rate; the routine does not compute a local rate from the analysis.

**Common mistakes / what the examiner looks for.**
- Claiming the USERMAT is a full rate-dependent (viscoplastic) law. It is not.
- Forgetting that ν is assumed.

**Likely follow-up.**
- *What does flag 4 + 1 = 5 mean?* A point at 200–300 °C whose plastic strain passed 0.0999.
- *How would you make the rate evolve?* Compute ε̇ = Δp/Δt from the increment and pass it to the network; that would also need rate-dependent verification.

---

# 2. Heterogeneous microstructure (pores) in FEM

Seven of ten teams were asked, in the same words: "How is the heterogeneous microstructure accounted for within the FEM simulation?"

<a id="q8"></a>
### Q8. How are the pores (the heterogeneous microstructure) represented in the bracket model?  [4 marks · Likelihood: High]
Why it may be asked: asked of 7 of 10 teams last year; our report says "we represented their combined effect through the material properties" (report p. 4) and "We treated each simulation as a representative volume of porous material" (report p. 11).

**Key idea.** The pores are **not meshed**. Their combined effect is **homogenised** into the material law: porosity enters the USERMAT through density (φ = 1 − ρ/2700) and through the shear modulus G. In each bracket run, every element has the same porosity. So the model captures how porosity changes the average stiffness and flow stress, but not the stress concentration around any single pore.

**Explanation.**

1. **The general concept.** There are four common ways to put a heterogeneous microstructure (grains, phases, pores) into an FE model:
   - **Explicit:** mesh the features themselves (each grain or pore is a region of the mesh). Accurate locally, but only possible for a small volume.
   - **Element-wise properties:** give each element its own property (for example a grain size or porosity drawn from a measured map).
   - **Homogenised (effective) law:** replace the microstructure by an equivalent uniform material whose law depends on microstructure variables. This is what we did.
   - **Concurrent (FE²):** solve a small representative-volume model at every integration point during the analysis. Very expensive.
2. **The equations.** Porosity from density: φ = 1 − ρ/ρ₀, with ρ₀ = 2700 kg/m³ (decision D2). Our flow stress is σ_y = f(T, ε̇, ρ, G, ε̄_p) (the JC-PINN), and the elastic stiffness is E = 2G(1 + ν). In the coupled runs G = 25300(1 − φ) MPa (decision D5).
3. **How it works.**
   - Small scale: each of the 73 supplied simulations gives one homogenised stress–strain curve for one (T, ε̇, ρ, G). We treated each one as the response of a representative volume (report p. 11).
   - Learning: the JC-PINN learns σ as a smooth function of these variables (report p. 9).
   - Large scale: at each integration point of the bracket, the USERMAT evaluates the JC-PINN with that run's ρ and G.
4. **In our project.**
   - Porosity levels: φ = 0, 4 and 7.85 % (ρ = 2700, 2592 and 2488.05 kg/m³) (report p. 11).
   - Two ways of applying it: density only, with G fixed at 24541 MPa; and density with G coupled by D5 (report p. 11).
   - Results: density only changes the bracket peak by −0.17 %; with G coupled, −3.38 % (numbers.json: PorDensPeakChangePct, GphiPeakChangePct).
   - What is lost: pore size, shape, orientation, clustering and location; local stress concentration at pores; cracks starting at pores; anisotropy from the build direction.

**Worked number.** Why not mesh the pores? The bracket volume is 7.78 × 10⁵ mm³ (report p. 11). If elements of about 50 µm were needed (an illustrative pore size; our pores were never measured), the count would be 7.78 × 10⁵/(0.05)³ ≈ **6.2 × 10⁹ elements**, against our 7,304. That is the "billions of elements" in our report (report p. 10).

**Exam answer: write this.**
1. The pores are not meshed; their effect is homogenised into the material law (scale separation: µm pores, a 230 mm bracket).
2. Each supplied simulation is treated as a representative volume of porous AlSi10Mg; it gives the homogenised Svm–E11 curve at one T, ε̇, ρ and G.
3. Porosity enters as φ = 1 − ρ/2700. The JC-PINN learns σ_y(T, ε̇, ρ, G, ε̄_p); its [1 − φ]^r term and the network's density input carry the porosity effect.
4. In ANSYS, the USERMAT receives ρ and G as material constants, so every integration point gets the porous flow stress; the elastic stiffness is E = 2G(1 + ν).
5. Runs at φ = 0, 4 and 7.85 %: density only (G fixed) and G coupled by G = 25300(1 − φ).
6. Porosity is uniform within each run. Local pore effects (stress concentration, crack initiation) are not represented.

**Common mistakes / what the examiner looks for.**
- Saying "the pores are modelled" without saying *how*. Say "homogenised" and name the variables.
- Not stating what is lost. He likes an honest limit.
- Mixing up density's role: here density stands for porosity, not mass or inertia (the analysis is static).

**Likely follow-up.**
- *Then where is the "multiscale" in your model?* The small-scale simulations are condensed into a learned law that runs at every integration point of the large-scale model (Q50).
- *Could two parts with the same φ behave differently?* Yes. One large surface pore can be worse than many small internal ones; our model cannot tell them apart.

---

<a id="q9"></a>
### Q9. Why not mesh the pores? Figure 2 calls the supplied data "RVE-type simulations": what is an RVE, and how does homogenisation pass information up to the bracket?  [4 marks · Likelihood: Medium]
Why it may be asked: our Figure 2 (report p. 9) uses the words "RVE-type simulations" and "homogenise: φ → ρ, G", and the examiner tests whether we understand them.

**Key idea.** A representative volume element (RVE) is the smallest piece of material that behaves like the whole material on average. Homogenisation averages the stress and strain over the RVE to get an effective law. We used the supplied simulations as RVE results. The JC-PINN turned them into a law that ANSYS evaluates at each integration point (a sampling point inside an element where the material law is evaluated).

**Explanation.**

1. **The general concept (Background).** An RVE must be **large compared with the microstructure** (it must contain many pores) and **small compared with the component** (so that the stress hardly varies across it). This is called **scale separation**: d_pore ≪ L_RVE ≪ L_part.
2. **The equations (Background).** The averages over the RVE volume V are

   σ̄ = (1/V)∫_V σ dV,   ε̄ = (1/V)∫_V ε dV,

   and the homogenised law is the relation σ̄ = f(ε̄, …). The RVE is loaded with special boundary conditions (periodic, uniform displacement or uniform traction).
3. **How it works.**
   1. Solve the RVE problem for a set of conditions (T, ε̇, porosity …).
   2. Record σ̄(ε̄) for each.
   3. Fit a constitutive law (or train an ML surrogate) to these curves.
   4. Use it as the material in the component model.
   This is **sequential (hierarchical) multiscale** modelling: the small-scale work is done first, offline. The alternative, **concurrent FE²**, solves an RVE at every integration point at every iteration. That would be far too costly for a bracket with thousands of integration points.
4. **In our project.**
   - The 73 supplied curves play the role of RVE results (report p. 9, Figure 2). Each gives Svm against E11 at one T, ε̇, ρ and G.
   - We did not see how the generator modelled the pores, or which solver it used. Why every curve softens is an open question (open question Q2).
   - The JC-PINN learns σ(T, ε̇, ρ, G, ε) from 36 training curves; the USERMAT uses it in the bracket.

**Worked number.** Scale separation for our case: pores are micrometres across (report p. 10), the element size is about 5 mm, and the bracket spans about 230 mm (report p. 3). So element/pore ≈ 5 mm / 50 µm = 100 (with the illustrative 50 µm pore size), and bracket/element ≈ 230/5 = 46. Each element can reasonably stand for a porous RVE.

**Exam answer: write this.**
1. An RVE is the smallest volume that represents the material on average: large compared with the pores, small compared with the part.
2. Homogenisation: σ̄ = (1/V)∫σ dV and ε̄ = (1/V)∫ε dV give an effective law σ̄(ε̄) that replaces the porous microstructure by an equivalent uniform material.
3. Meshing every pore in a 230 mm bracket would need billions of elements, so we used sequential (offline) multiscale modelling.
4. The 73 supplied simulations act as RVE results: Svm(E11) at given T, ε̇, ρ, G.
5. The JC-PINN learns this homogenised law; the USERMAT evaluates it at each integration point of the bracket.
6. Limit: we do not know how the generator modelled the pores, so we cannot check the RVE itself.

**Common mistakes / what the examiner looks for.**
- Defining an RVE as "a small cube". Say *why* it is representative (size conditions).
- Not naming the type of coupling (sequential vs concurrent).

**Likely follow-up.**
- *What boundary conditions does an RVE need?* Periodic conditions are the usual choice: opposite faces deform alike, as if the RVE were one tile of a repeating pattern. Uniform displacement gives a stiffer estimate, and uniform traction a softer one.
- *Was your RVE size checked?* No; the RVE simulations were supplied, and their set-up was not documented.

---

<a id="q10"></a>
### Q10. How would you model porosity that varies from place to place in the bracket?  [4 marks · Likelihood: Medium]
Why it may be asked: a natural follow-up to "heterogeneous microstructure" (Q8); in our runs porosity is uniform over the whole bracket (report p. 11).

**Key idea.** Divide the mesh into zones and give each zone its own porosity, so its own (ρ, G) in the USERMAT constants. The zones can come from a measured porosity map (for example a CT scan). Our USERMAT already supports this: each ANSYS material number can carry its own TB,USER constants.

**Explanation.**

1. **The general concept.** A **spatially varying (graded) property** is handled in FE by assigning properties element by element or zone by zone. The zone must be larger than an RVE, otherwise the homogenised law is not valid there.
2. **The equations.** For zone i: φ_i from CT, ρ_i = 2700(1 − φ_i), G_i = 25300(1 − φ_i) (D5). The USERMAT then uses σ_y(T, ε̇, ρ_i, G_i, ε̄_p) and E_i = 2G_i(1 + ν).
3. **How it works.**
   1. Measure porosity in 3D (X-ray computed tomography, CT).
   2. Average the voxels over each element to get φ per element.
   3. Group the elements into a few porosity bins (for example 0–2 %, 2–4 %, …).
   4. Give each bin its own material number and `TBDATA` line (ρ_i, G_i).
   5. Solve as before, and compare with the uniform-porosity run.
   A neater option is a small code change: store φ in a state variable, set it per element at the start (ANSYS `INISTATE`), and read it inside the USERMAT instead of constant 3.
4. **In our project.**
   - All our runs used one porosity for the whole bracket (report p. 11).
   - The R10 fillet is the most stressed real feature (4.14 MPa/kN of maximum principal stress, elastic run; `bracket/ansys_usermat/zones_uy_2026-11-18/README.md`). A pore-rich zone there would matter most.
   - **Background (not measured for our bracket):** in LPBF, porosity can be higher near contours and down-facing surfaces.

**Worked number.** For a zone at φ = 6 %: ρ = 2700 × 0.94 = 2538 kg/m³ and G = 25300 × 0.94 = 23,782 MPa. Both are inside the data ranges (ρ 2488.05–2700; G 23,313.95–25,300), so the USERMAT raises no range flag.

**Exam answer: write this.**
1. Map porosity in 3D (CT scan) and average it per element.
2. Group elements into porosity bins; each bin is a separate ANSYS material with its own TB,USER constants (ρ_i = 2700(1 − φ_i), G_i = 25300(1 − φ_i)).
3. The USERMAT then gives each zone its own flow stress and stiffness.
4. Keep each zone larger than an RVE so the homogenised law is still valid.
5. Alternatively store φ per element as a state variable (INISTATE) and read it in the USERMAT (small code change).
6. Most important zone for us: the R10 fillet, the highest real stress feature.
7. Our submitted runs used uniform porosity, so this is future work.

**Common mistakes / what the examiner looks for.**
- Suggesting a mesh finer than the RVE with homogenised properties (inconsistent).
- Forgetting that G should change with φ too, not only ρ.

**Likely follow-up.**
- *Would the bracket's weakest point move?* Possibly; a porous zone at the fillet would lower the first-yield load there.
- *How fine should the zones be?* Coarser than the RVE, but fine enough to follow the measured gradient.

---

<a id="q11"></a>
### Q11. How would you extend your framework to include pore size, shape and location, not only the porosity fraction?  [9 marks · Likelihood: Low]
Why it may be asked: last year Team 4's 9-point question was "how would you account for [a new microstructure feature] within the developed framework?"; our report lists microstructure and validation as future work (report p. 27).

**Key idea.** Porosity fraction alone cannot describe damage, because a single large or sharp pore near a surface is much worse than many small round ones. To include pore size, shape and location, we would add **pore descriptors** (numbers that summarise the pores) at every scale. We would measure them by CT, simulate their effect in RVEs with explicit pores, and add them as inputs to the ML law. The USERMAT would carry them into the bracket, and the largest pore would be the initial flaw in the fracture check.

**Explanation.**

1. **The general concept.** A microstructure is described by **descriptors**: numbers that summarise it. Porosity fraction is the simplest. Better descriptors include the pore size distribution, the largest pore size, the shape (sphericity or aspect ratio), the orientation and the distance from the surface.
2. **The equations (Background).**
   - **Stress concentration:** a spherical hole in an elastic solid raises the local stress by a factor of about 2 (Background: the classical spherical-cavity solution); a sharp lack-of-fusion void raises it much more.
   - **Porous plasticity (Gurson–Tvergaard–Needleman, GTN):** a yield function that depends on the void volume fraction f and on the mean stress, Φ = (q/σ_y)² + 2q₁f cosh(3q₂σ_m/2σ_y) − (1 + q₃f²) = 0 (Background: Gurson 1977; Tvergaard and Needleman 1984). Voids grow faster under high triaxiality.
   - **Defect size for fatigue:** Murakami's √area of the largest defect (Background: Murakami, *Metal Fatigue*, 2002).
3. **How it works: the extended framework.**

```
 CT scan of coupons/brackets ─► pore descriptors per region:
   φ, largest pore √area, sphericity, distance to surface
        │
        ▼
 RVE simulations with explicit pores (new data, many descriptor values)
        │   homogenised σ̄(ε̄) + local peak stress / damage onset
        ▼
 ML law: JC-PINN with extra inputs (descriptors), or a GTN-type law with ML-fitted constants
        │   (a NEW model, trained on new data; the locked model stays as submitted)
        ▼
 USERMAT: per-element descriptors as state variables; void fraction can evolve (GTN)
        │
        ▼
 Bracket FE ─► largest pore at the R10 fillet used as initial flaw a₀ in the FAD (Q40)
        │
        ▼
 Validation: coupon tests with CT before testing; one bracket test
```

4. **In our project.**
   - Our data contain only one porosity variable, density (report p. 4). Pore size, shape and location were never supplied or measured.
   - Our fracture check used through-thickness cracks of 1–30 mm at the R10 fillet (report p. 23). A real pore would be a much smaller, embedded flaw, so the check would need a different crack shape.
   - Any such model would be **new work on new data**. The submitted, locked model would stay unchanged (decision A3).

**Worked number.** The present inputs are 5 (T, log₁₀ ε̇, ρ, G, ε). Adding three descriptors (largest pore size, sphericity, distance to surface) makes 8 inputs. The first layer of a 16-neuron network would then have 8 × 16 + 16 = 144 parameters instead of 5 × 16 + 16 = 96, so each network has 385 + 48 = **433** parameters. More data would be needed to train it.

**Exam answer: write this.** (about 400 words)

*Why φ is not enough.* Two brackets with the same porosity can behave very differently. A single large, irregular lack-of-fusion void near the R10 fillet concentrates stress far more than many small, round gas pores in the core. Strength, ductility, fracture and especially fatigue depend on the size, shape and location of the worst pore, not only on the average fraction. Our model, like our data, has only one porosity variable (φ = 1 − ρ/2700).

*Step 1: measure descriptors.* Use X-ray CT on coupons and on the bracket to get the pore size distribution, the largest pore (Murakami's √area), sphericity and distance to the surface, region by region.

*Step 2: new RVE simulations.* Build RVEs with explicitly meshed pores covering a range of these descriptors, at several temperatures and rates. Record the homogenised curves and the local peak stress or damage onset.

*Step 3: extend the ML law.* Add the descriptors as inputs to the correction network (5 → 8 inputs), or keep a physics backbone that already contains void effects, such as the GTN porous-plasticity yield function, whose constants an ML model can fit. Train and select on training cases only, with the same lock-then-test protocol. This is a new model; our submitted model stays locked.

*Step 4: carry it into ANSYS.* Store the descriptors per element as state variables in the USERMAT. With a GTN-type law, the void fraction can grow with plastic strain and triaxiality, which our J2 law cannot do.

*Step 5: fracture and fatigue.* Treat the largest pore near the fillet as the initial flaw a₀ in the BS 7910 failure assessment, and add a fatigue crack-growth check, because flight loads are cyclic.

*Step 6: validate.* CT-scan coupons before testing them at the data's temperatures and rates; then test one bracket and compare the force–displacement curve.

*Sketch (describe in words):* a vertical flowchart: CT → descriptors → RVEs with explicit pores → ML law with descriptor inputs → USERMAT with state variables → bracket FE → FAD with a₀ = largest pore → validation tests. Add a feedback arrow from the tests back to the ML law.

*Conclusion.* The framework stays the same (micro data → learned law → USERMAT → bracket → fracture check), but each level gains pore descriptors. The most important change is using the worst pore, not the average, because that is where failure starts.

**Common mistakes / what the examiner looks for.**
- Only saying "add more inputs". Say where the data come from and how they reach ANSYS.
- Forgetting fatigue: pores matter most under cyclic loads.
- Implying the locked model would be changed.

**Likely follow-up.**
- *Why GTN rather than J2?* J2 ignores the mean stress; void growth depends strongly on it (triaxiality).
- *How many new simulations would you need?* Enough to cover each descriptor at several levels at each temperature and rate; at least as many as now for each new input level.

---

# 3. Mesh, element type, symmetry and boundary conditions

Seven teams were asked about meshing. Four got the same 9-point question: "Explain the effect of mesh size and type on the sensitivity of [microstructure variable] and strain rate on the observed plastic deformation."

<a id="q12"></a>
### Q12. Halving the element size lowered the bracket peak by 9.8 %, more than any porosity effect. Explain the effect of mesh size and type on your results and on their sensitivity to porosity and strain rate: localisation, the missing length scale and regularisation.  [9 marks · Likelihood: High]
Why it may be asked: Teams 7, 9, 11 and 12 all got the generic 9-point mesh question. Our report has a real mesh study (report pp. 22–23, Figures 18–20) and says that the mesh effect exceeds the porosity effect.

**Key idea.** For a material that softens, the strain collects in a narrow band one element wide. A smaller element makes the band thinner, so less energy is needed and the force drops. That is why halving the element size changed the elastic stiffness by only −0.11 % but the peak by −9.8 %. The cause is the missing material length scale, not the element type. Regularisation (giving the law a length) would fix it.

**Explanation.**

1. **The general concept.**
   - **Mesh convergence** means that refining the mesh no longer changes the answer. For elastic and hardening materials, results converge as the elements get smaller.
   - **Localisation (Background).** If the flow stress falls with strain (H < 0), an element that yields slightly more becomes weaker and takes even more strain. The strain concentrates in a band. In a classical (local) continuum, nothing sets the band's width, so it shrinks to one element. Mathematicians say the equations lose **ellipticity**. In simple words, after the peak the problem no longer has one solution that is independent of the mesh.
   - **Element type** (linear or quadratic, tetrahedral or hexahedral) affects accuracy at stress concentrations and in bending. It cannot supply a missing length scale.
2. **The equations (Background).** Energy dissipated per unit area of the band ≈ h × ∫σ dε_p, where h is the band width, here about one element size. Halving h roughly halves the dissipated energy, so failure becomes "cheaper" and the force after the peak falls.

   **Regularisation** gives the law a length ℓ. Three common ways (Background):
   - **crack band:** scale the softening slope with the element size, so that the energy per unit area, G_f, stays fixed (Bažant and Oh 1983);
   - **gradient-enhanced or nonlocal models:** average the strain over a length ℓ (Peerlings et al. 1996);
   - **phase-field damage:** a smooth damage field with its own length scale.
3. **How it works: our mesh study.**
   - Same geometry, supports and load. Each 20-node SOLID186 element was split 2 × 2 × 2 in its own shape functions: 7,304 → 58,432 elements, about 5 mm → 2.5 mm (numbers.json: MeshElemCoarse, MeshElemFine). This is uniform h-refinement (smaller elements, same order), not a new mesh.
   - The same refinement was repeated with the hardening Workbench EP material as a control.
4. **In our project.**

| Quantity | 5 mm | 2.5 mm | Change | Source |
|---|---:|---:|---:|---|
| Initial stiffness | 119.95 kN/mm | 119.82 kN/mm | −0.11 % | numbers.json: MeshStiffChangePct |
| Peak reaction | 100.5 kN at 1.150 mm | 90.6 kN at 0.845 mm | **−9.8 %** | numbers.json: BrMeshPeakChangePct, MeshPeakFinekN |
| Force at UY = 1.150 mm | 100.5 kN | 81.2 kN | −19.2 % | numbers.json: MeshForceMidChangePct |
| Force at 2 mm | 86.3 kN | 77.4 kN | −10.3 % | numbers.json: MeshFinalChangePct |
| Max element EQPS (equivalent plastic strain) | 0.12 | 0.32 | ×2.66, still rising | numbers.json: MeshEqpsCoarse, MeshEqpsFine |
| Elements past ε̄_p = 0.0999 | 102 | 648 | | numbers.json: BrUsermatFlagged, MeshFlagFine |
| Hardening EP control: force | | | at most 0.7 % | numbers.json: MeshEpMaxChangePct |

   - So 93–98 % of the force change comes from the softening (numbers.json: MeshSofteningShareMin/Max; report p. 23).
   - The plastic strain localises at the **loaded half of the bore** (`mesh_uy_2026-11-18/README.md`).
   - **Element type:** quadratic SOLID186 hexahedra with 64 wedges (`mesh_2026-11-17/README.md`). The elastic stiffness changed by only −0.11 %, so the element type and size are adequate for the elastic part.
   - **Sensitivity to porosity:** the porosity effects on the peak (−0.17 % density only; −3.38 % with G coupled) are smaller than the mesh effect (−9.8 %) (report p. 22, Figure 18). Porosity cases can be compared *relative to each other* on the same mesh, but their absolute forces are not converged.
   - **Sensitivity to strain rate:** every bracket run used 10⁻⁴ s⁻¹, so the mesh effect on rate sensitivity was not tested. In the material model, a faster rate starts 25 % higher but ends 16 % lower over the data range (sensitivity_study_point.json), so it softens faster. We would *expect* stronger localisation at faster rates, but this is untested.

**Worked number.** −9.8 % (mesh) ÷ −3.38 % (coupled porosity) ≈ **2.9**: the mesh changes the peak about three times as much as the full porosity range. And 90.6/100.5 − 1 = −9.85 %, reported as −9.8 % from the unrounded forces.

**Exam answer: write this.** (about 450 words)

*What we did.* We refined the bracket mesh uniformly, splitting every element 2 × 2 × 2. The mesh went from 7,304 quadratic SOLID186 elements of about 5 mm to 58,432 of about 2.5 mm. The geometry, supports and load (UY = +2 mm on the upper half of the bore) stayed the same. We repeated it with the hardening Workbench EP material.

*What we found.* The elastic stiffness changed by only −0.11 %, so the elastic answer has converged. But with the JC-PINN USERMAT, the peak reaction fell by 9.8 % (100.5 → 90.6 kN), the force at 1.150 mm by 19.2 % and at 2 mm by 10.3 %. The largest plastic strain rose from 0.12 to 0.32 and was still rising. With the hardening EP material the force changed by at most 0.7 %. So 93–98 % of the change comes from our material's softening.

*Why (localisation).* Every supplied curve softens, so our hardening modulus is negative. When one element yields a little more than its neighbours, it becomes weaker and takes more strain. The strain collects in a band one element wide, here at the loaded half of the bore. A local continuum law has no length scale, so the band width is set by the mesh. The energy dissipated per unit area is about h∫σdε_p; halving h halves it, so the structure fails "more easily" and the force after yield drops. Mathematically, the problem loses ellipticity once the tangent turns negative: it no longer has a mesh-independent solution.

*Mesh type.* Our quadratic hexahedra (with 64 wedges) model bending and the curved bore and fillet well, as the converged stiffness shows. Changing to tetrahedra or to higher-order elements would not remove the localisation, because the cause is in the material law, not the interpolation.

*Effect on sensitivity.* The porosity effects (−0.17 % density only, −3.38 % with G coupled) are smaller than the mesh effect. So we can compare porosity cases only on the same mesh, as relative changes. The strain rate was fixed at 10⁻⁴ s⁻¹ in all bracket runs. A faster rate softens faster in our model, so we would expect stronger localisation, but we did not test it.

*Fix (regularisation).* Give the material a length scale: a crack-band method that scales the softening with element size to keep the fracture energy fixed; a gradient-enhanced or nonlocal model; or phase-field damage. Each needs an extra, calibrated parameter. Smaller load steps do not help.

*Sketch (describe in words):* two force–displacement curves rise together. The 2.5 mm curve then peaks lower and earlier (90.6 kN at 0.845 mm) and stays below the 5 mm curve (100.5 kN at 1.150 mm). Beside them, draw a band of red elements at the loaded half of the bore; the band is narrower on the finer mesh.

*Conclusion.* Our post-yield bracket forces, including the 100.5 kN peak, are mesh dependent. They are useful only for comparing cases on the same mesh, not as a strength.

**Common mistakes / what the examiner looks for.**
- Saying "the finer mesh is more accurate, so 90.6 kN is right". With softening and no length scale, there is no converged value to approach.
- Blaming the element type. The EP control proves the cause is the softening.
- Forgetting to link back to porosity and strain rate, which the question asks about.

**Likely follow-up.**
- *Would a third, finer mesh help?* It would show the trend continuing (the force keeps falling), not a converged value.
- *Is the elastic result trustworthy?* Yes: the stiffness changed by only −0.11 %.

---

<a id="q13"></a>
### Q13. Why SOLID186 elements of about 5 mm (7,304 elements)? What element types did you use, and why?  [4 marks · Likelihood: High]
Why it may be asked: Teams 1 and 2 were asked to explain their element choice "with a schematic and equation"; our report names SOLID186, SOLID185 and PLANE183 (report pp. 9, 20).

**Key idea.** We used quadratic elements because the bracket bends and has curved edges (the Ø10 mm bore and the R10 fillet). SOLID186 is a 20-node quadratic brick; our 5 mm mesh has 7,304 of them (hexahedra plus 64 wedges). A single linear SOLID185 brick was enough for the uniaxial USERMAT test. The 2D crack model used quadratic PLANE183 elements in plane strain, with quarter-point elements at the crack tip.

**Explanation.**

1. **The general concept.** An element interpolates the displacement from its nodes: **u**(ξ, η, ζ) = Σ N_i(ξ, η, ζ) **u**_i, where N_i are shape functions. **Linear** elements (8-node brick) give a constant-ish strain inside the element; **quadratic** elements (20-node brick) give a strain that varies linearly, so they follow bending and stress gradients with fewer elements.
   - **Hexahedra (bricks)** are more accurate per node and less prone to locking. **Tetrahedra** mesh any shape automatically but need more nodes for the same accuracy; linear tetrahedra are too stiff in bending.
2. **The equations.** Strain from nodal displacements: **ε** = **B d**, where **B** holds the shape-function derivatives. Element stiffness: **K**_e = ∫ **B**ᵀ **D B** dV.

   For the crack tip, moving the mid-side nodes of a quadratic element to the **quarter point** makes the displacement vary as √r and the strain as 1/√r, the exact crack-tip singularity (Background).
3. **How it works.**
   - Our bracket is a straight 40 mm extrusion of a 2D profile (report p. 11), so it can be **swept** into bricks. Only 64 elements are wedges (prisms) (`mesh_2026-11-17/README.md`).
   - Element size about 5 mm: 34,763 nodes, solved in 46 s with the USERMAT (`mesh_uy_2026-11-18/README.md`).
4. **In our project.**

| Element | Description | Used for | Source |
|---|---|---|---|
| SOLID186 | 20-node quadratic 3D solid (hex, with wedge form) | the bracket: 7,304 elements, ~5 mm; 58,432 at ~2.5 mm | report p. 9; numbers.json: MeshElemCoarse, MeshElemFine |
| SOLID185 | 8-node linear 3D brick | the single-element USERMAT test (uniform stress, so linear is enough) | report p. 20 |
| PLANE183 | 8-node quadratic 2D, plane strain | the cracked 2D section; quarter-point elements at the tip (KSCON), 2 mm elsewhere | report p. 9; `crack2d_2026-11-20/README.md` |

**Worked number.** With a nominal size of 5 mm, the Ø10 mm bore (circumference π × 10 = 31.4 mm) has only about 31.4/5 ≈ **6 element edges** around it, and the 40 mm thickness about 8 elements. That is coarse at the bore, and it is one reason why the local plastic strain there is not converged (Q12).

**Exam answer: write this.**
1. Bracket: SOLID186, a 20-node quadratic brick; 7,304 elements of about 5 mm (hexahedra plus 64 wedges).
2. Quadratic because the bracket bends under +P_y and has curved edges (Ø10 bore, R10 fillet): u = ΣN_i u_i with quadratic N_i gives a linearly varying strain, ε = Bd.
3. Hex rather than tet: the bracket is a straight 40 mm extrusion, so it can be swept into bricks, which are more accurate per node and do not lock like linear tets.
4. SOLID185 (linear brick) for the single-element test, where the stress is uniform.
5. PLANE183 in plane strain for the cracked 2D section, with quarter-point elements at the tip to capture the 1/√r singularity; K_I from the interaction integral.
6. The size gave a converged elastic stiffness (−0.11 % on halving) but not converged post-yield forces (Q12).

**Common mistakes / what the examiner looks for.**
- Calling our mesh tetrahedral. It is hexahedral with a few wedges.
- Not giving a reason tied to the geometry and the loading.
- He likes a sketch: draw a 20-node brick (8 corner nodes, 12 mid-side nodes).

**Likely follow-up.**
- *Why not tetrahedra, as Workbench often defaults to?* They are fine for complex shapes; ours is an extrusion, so bricks are better. Quadratic tetrahedra (SOLID187) would also work, and our USERMAT supports them.
- *What is a quarter-point element?* A quadratic element whose mid-side nodes next to the tip are moved to a quarter of the edge length, giving the 1/√r strain field.

---

<a id="q14"></a>
### Q14. Was geometric symmetry used? If not, why?  [4 marks · Likelihood: High]
Why it may be asked: asked of Team 6 last year; our 3D model is a full bracket (report pp. 9, 11) although the bracket is an extrusion.

**Key idea.** No symmetry plane was used in the 3D model. The planform is not symmetric, so no in-plane symmetry exists. The bracket *is* symmetric about its mid-thickness plane, and so are the supports and the load, so a half-thickness model would have been valid. We kept the full model because it was the team's unchanged Workbench mesh, it was cheap (46 s), and a softening material can localise unsymmetrically. For the crack study we used an even stronger reduction: a 2D plane-strain section.

**Explanation.**

1. **The general concept.** Suppose the geometry, the material, the supports and the loads are all symmetric about a plane. Then you can model half the part and put a **symmetry boundary condition** on the cut: no displacement normal to the plane (and no rotation for shells). This halves the cost.
2. **The equation.** On a symmetry plane z = z₀: u_z = 0, and the shear tractions in the plane are zero.
3. **How it works.** Check all four conditions: geometry, material, supports, loads. If any one is unsymmetric, the full model is needed.
4. **In our project.**
   - **In-plane (x–y):** not symmetric. The lower and diagonal arms are at different angles and the bore is at one corner (report p. 11, Figure 4).
   - **Through the thickness (z):** the bracket is a straight 40 mm extrusion; both mounting faces are fully fixed through the thickness; the load UY is applied to all upper-half bore nodes through the thickness; the material is isotropic. So a half model with u_z = 0 at z = 20 mm would have been valid.
   - **Why we did not use it:**
     1. We converted the team's Workbench mesh to MAPDL without changing the mesh or supports (decision R3; `bracket/ansys_usermat/make_decks.py`).
     2. The full model was cheap: 46 s on the 5 mm mesh (`mesh_uy_2026-11-18/README.md`).
     3. With a softening material, the strain may localise unsymmetrically. A half model would force a symmetric pattern.
   - **What we would gain:** the 2.5 mm run took 3,635 s; a half model would roughly halve that.
   - **For the crack study** we used a 2D plane-strain section (report pp. 9, 23), which is a bigger reduction than symmetry and is justified by the extrusion.

**Worked number.** 3,635 s for the full 2.5 mm model (`mesh_uy_2026-11-18/README.md`) → about 1,800 s for a half-thickness model (assuming cost scales with element count; an estimate, not a run).

**Exam answer: write this.**
1. Symmetry needs symmetric geometry, material, supports and loads.
2. In-plane, our bracket is not symmetric (two arms at different angles, bore at one corner), so no in-plane symmetry plane exists.
3. Through the thickness it is symmetric: a 40 mm extrusion, both mounting faces fixed through the thickness, UY applied through the thickness, isotropic material. A half model with u_z = 0 at mid-thickness would be valid.
4. We kept the full 3D model: it is the team's unchanged Workbench mesh, it solved in 46 s, and a softening material may localise unsymmetrically, which a half model would suppress.
5. For the crack study we used a 2D plane-strain section (PLANE183), an even stronger reduction justified by the extrusion.
6. On the 2.5 mm mesh (3,635 s), a half model would have saved about half the time.

**Common mistakes / what the examiner looks for.**
- Answering only "the part is not symmetric". Ours is symmetric through the thickness; say so.
- Forgetting the load and supports in the symmetry check.

**Likely follow-up.**
- *Is a plane-strain section the same as symmetry?* No. Plane strain assumes the strain along the thickness is zero everywhere, which suits a thick extrusion; it is a dimensional reduction, not a symmetry.
- *Did 2D and 3D agree?* The 2D section is 9.6 % stiffer elastically and collapses 12.4 % lower (Q40).

---

<a id="q15"></a>
### Q15. Explain your boundary conditions: why is the upper half of the bore displaced by U_Y = +2 mm, and why displacement control rather than force control?  [4 marks · Likelihood: High]
Why it may be asked: our report shows the load choice in Figure 1 (p. 4) and describes a correction made on 18 November (p. 11); the examiner often checks loads and supports (Team 6, Q4–Q5).

**Key idea.** Both mounting faces are fully fixed, because they are bolted to the rib. The wing load reaches the bracket through a pin in the Ø10 mm bore, pushing in +y. A pin can only push, so it bears on the upper half of the bore; a gap opens on the lower half. We imposed U_Y = +2 mm on the upper-half bore nodes and read the reaction force. Displacement control lets ANSYS follow the force after it peaks, which force control cannot do.

**Explanation.**

1. **The general concept.**
   - **Supports** remove rigid-body motion and represent the connection to the rest of the structure.
   - **Force control** applies a force and solves for displacement. At a peak (a limit point), the tangent stiffness becomes zero and then negative, so the solver cannot find a solution for a larger force, and Newton–Raphson fails.
   - **Displacement control** applies a displacement and computes the reaction. The reaction can rise, peak and fall, so the whole curve is traced.
2. **The equation.** At the peak, dF/du = K_t = 0. After it, K_t < 0. Under force control the next step needs F > F_peak, which has no solution. Under displacement control the next step needs u > u_peak, which always has a solution.
3. **How it works.**
   - Fix all degrees of freedom on both 50 × 40 mm mounting faces (report p. 11).
   - Select the bore nodes with y ≥ 0; set UY = +2 mm, ramped in substeps; leave UX and UZ free (report p. 11).
   - Record the reaction along y at the fixed support (−RFY) against the imposed UY (`results_uy_2026-11-18/README.md`).
4. **In our project.**
   - **Correction:** the team's first Workbench file moved the whole bore by UX = −2 mm. On 18 November we corrected it to UY = +2 mm on the upper half (the pin load +P_y), and every bracket study was re-run (report p. 11).
   - **Result:** the JC-PINN reaction peaks at 100.5 kN at UY = 1.150 mm and falls to 86.3 kN at 2 mm (numbers.json: BrUsermatPeakkN, BrUsermatPeakU, BrUsermatFinalkN). Force control would have stopped at the peak.
   - **Limits:** 2 mm is a way to load the model, not a service load; no service load exists (`results_uy_2026-11-18/README.md`). Imposing the same UY on every upper-bore node acts like a rigid, bonded pin; a contact model with a separate pin would spread the load more realistically and lower the local strain at the bore.

**Worked number.** Elastic check: F = k·u = 140.8 kN/mm × 2 mm = **281.6 kN**, which matches the elastic reaction of 281.5 kN at 2 mm (numbers.json: BrElasticStiff, BrElasticFinalkN). The elastic model is linear, as it should be.

**Exam answer: write this.**
1. Supports: all degrees of freedom fixed on both 50 × 40 mm mounting faces (bolted to the rib).
2. Load: the wing load +P_y passes through a pin in the Ø10 mm bore. A pin only pushes, so it bears on the upper half of the bore and a gap opens below (report Figure 1).
3. So we imposed UY = +2 mm on the bore nodes with y ≥ 0 (UX, UZ free) and read the reaction −RFY at the supports. This replaced the earlier UX = −2 mm on the whole bore (corrected 18 Nov).
4. Displacement control, because our material softens: the reaction peaks (100.5 kN at 1.150 mm) and then falls (86.3 kN at 2 mm). At the peak dF/du = 0, so force control cannot go further; displacement control can trace the falling branch.
5. Limits: 2 mm is not a service load, and a uniform imposed UY acts like a rigid bonded pin; a contact model would be more realistic.

**Common mistakes / what the examiner looks for.**
- Loading the whole bore. A pin cannot pull the lower half.
- Saying "2 mm is the service displacement". It is not.

**Likely follow-up.**
- *Why not use contact with a pin?* It is more realistic but adds a contact nonlinearity on top of a softening material; it is a good next step.
- *Why 2 mm?* Large enough to pass the peak and follow the softening; it has no physical meaning as a service load.

---

# 4. Explain a figure or result

Five teams got a 9-point question that printed one of their figures and asked whether it was reasonable. He chose the figure with the oddest values. These are ours.

<a id="q16"></a>
### Q16. Explain Figure 14: the elastic bracket reaches 281.5 kN, the elastic–plastic (EP) bracket 220.5 kN, and the JC-PINN bracket peaks at 100.5 kN and then falls. Why do the curves differ, and is the result reasonable?  [9 marks · Likelihood: High]
Why it may be asked: kind-A 9-point questions went to 5 of 10 teams; Figure 14 (report p. 21) shows a falling force, which looks odd at first sight, and three very different peaks.

**Key idea.** The three curves differ because the three materials differ in **stiffness** (E), **yield stress** and the **sign of hardening**. The JC-PINN material is softer (E = 65,279 against 76,600 MPa), yields much earlier (136 against 251 MPa) and **softens**, so the bracket's force peaks and then falls. Two checks show that ANSYS is doing exactly what each material law says. But the JC-PINN peak is not a strength: it depends on the mesh, and the softening in the data has an unknown cause.

**Explanation.**

1. **The general concept.** For the same geometry, supports and imposed displacement, the force–displacement curve of a structure reflects its material:
   - the **initial slope** scales with Young's modulus E;
   - the curve bends over when the most stressed points **yield**;
   - after that it keeps rising if the material **hardens** (H > 0), flattens if it is perfectly plastic (H = 0), and can **fall** if it **softens** (H < 0).
2. **The equations.** Initial stiffness k ∝ E (same geometry, same ν). Uniaxial tangent Et = EH/(E + H) (Q3): positive for the EP card, negative for the JC-PINN after yield.
3. **How it works: reading Figure 14.**
   - **Left plot (reaction against imposed UY):**
     - Elastic (grey, dashed): a straight line, 140.8 kN/mm, reaching 281.5 kN at 2 mm.
     - EP (blue): the same initial slope, bends over after yield, and is still rising at 2 mm (220.5 kN).
     - JC-PINN (red): a lower initial slope (120.0 kN/mm), peaks at 100.5 kN at UY = 1.150 mm, then falls to 86.3 kN at 2 mm.
   - **Right plot (largest element von Mises stress):** the elastic stress rises without limit (690 MPa at 2 mm); the EP stress rises slowly to 321 MPa; the JC-PINN stress stops at 136.0 MPa, its flow stress at first yield.
4. **In our project.**

| | Elastic | EP (MISO) | JC-PINN USERMAT | Source |
|---|---:|---:|---:|---|
| E (MPa) | 76,600 | 76,600 | 65,279 (= 2G(1 + ν)) | complete-study-guide.md §39 |
| Yield | none | 251.45 MPa, hardening to 524.3 MPa | 136.06 MPa, softening | complete-study-guide.md §39; numbers.json: ClStudyFlowStress |
| Initial stiffness (kN/mm) | 140.8 | 140.8 | 120.0 | numbers.json: BrElasticStiff, BrUsermatStiff |
| Reaction at 2 mm (kN) | 281.5 | 220.5 | 86.3 (peak 100.5 at 1.150 mm) | numbers.json |
| Max element von Mises at 2 mm (MPa) | 690 | 321 | 136.0 | numbers.json: BrElasticFinalStress, BrEpFinalStress, BrUsermatPeakStress |
| Max plastic strain at 2 mm | 0 | 0.012 | 0.12 | numbers.json: BrEpEqps, BrUsermatEqps |

   **Two checks that the run is right:**
   1. Stiffness ratio 120.0/140.8 = **0.852** = 65,279/76,600, the ratio of the elastic moduli (numbers.json: BrStiffRatio; report p. 20). So the lower stiffness is pure elasticity, not a network effect.
   2. The peak element stress, 136.0 MPa, equals the model's flow stress at first yield, 136.06 MPa (report p. 20).

   **Where the plastic strain goes:** the JC-PINN's largest plastic strain is at the loaded half of the bore; the EP card's is at the R10 crotch fillet (`results_uy_2026-11-18/README.md`).

**Worked number.** 120.0/140.8 = 0.8523 and 65,279/76,600 = 0.8522: the same to three figures. And 251.45/136.06 = 1.85: the EP card yields at 1.85 times the JC-PINN stress.

**Exam answer: write this.** (about 450 words)

*What the figure shows.* Figure 14 compares three materials on the same 5 mm bracket mesh (7,304 SOLID186), with the same supports and the same load (UY = +2 mm on the upper half of the bore). The left plot is the reaction against the imposed displacement; the right plot is the largest element von Mises stress.

*Why they differ.* (1) **Stiffness.** The elastic and EP cards use E = 76,600 MPa (the Workbench card); the USERMAT uses E = 2G(1 + ν) = 65,279 MPa from G = 24541 MPa and the assumed ν = 0.33. The initial slopes are 140.8 and 120.0 kN/mm; their ratio, 0.852, equals the ratio of the moduli exactly. (2) **Yield.** The elastic card never yields, so its force grows linearly to 281.5 kN and its stress to an unrealistic 690 MPa. The EP card yields at 251 MPa and hardens, so its force is still rising at 2 mm (220.5 kN). Our JC-PINN yields at 136.06 MPa, so the bracket yields much earlier: first plastic strain appears at the R10 fillet at about UY = 0.55 mm. (3) **Hardening sign.** Every supplied curve softens, so our H < 0. Once enough of the bracket has yielded, the softening outweighs the elastic regions still loading, and the reaction peaks (100.5 kN at 1.150 mm) and falls (86.3 kN at 2 mm). The element stress cannot rise above 136 MPa, as the right plot shows.

*Is it reasonable?* Within the model, yes: two checks tie the bracket to the material (the 0.852 stiffness ratio and the 136.0 MPa stress ceiling). Displacement control correctly follows the falling branch.

*What is not reasonable to claim.* (a) The falling force comes from the softening in the supplied data, whose physical cause is unknown (open question Q2); a real aluminium bracket would normally harden at first. (b) The peak is mesh dependent: 90.6 kN on the 2.5 mm mesh (−9.8 %). (c) The EP card is a different material condition with no recorded source, so it is a reference, not a validation. (d) 2 mm is not a service load. (e) 102 elements passed ε̄_p = 0.0999, where our flow stress is held flat (extrapolation).

*Sketch (describe in words):* three curves from the origin: a straight dashed line; a curve with the same start that bends and keeps rising; a lower-slope curve that rises, rounds over at about 1.15 mm and slopes down. Label the peak 100.5 kN.

*Conclusion.* The differences are explained by E, yield stress and the sign of H. The figure is a correct solution of our model, but the JC-PINN peak is a mesh-dependent numerical peak, not a failure load.

**Common mistakes / what the examiner looks for.**
- Saying "the JC-PINN bracket is weaker, so porosity weakens it". The three curves differ in material, not porosity.
- Treating 100.5 kN as the bracket's strength.
- Not explaining the stress ceiling at 136 MPa in the right plot.

**Likely follow-up.**
- *Why does the EP plastic strain sit at the fillet but ours at the bore?* The EP card hardens, so plasticity spreads to the most stressed real feature, the fillet. Ours softens, so strain concentrates where yielding grows fastest: the loaded half of the bore, under the imposed displacement.
- *Which curve would a test give?* None of them for certain; we have no experiment. A real bracket would likely harden first and fail by fracture or necking.

---

<a id="q17"></a>
### Q17. Explain Figure 15. A large region sits at the contour maximum of about 136 MPa, the R10 fillet yields first, and the fixed faces show high stress. Is this reasonable?  [9 marks · Likelihood: Medium]
Why it may be asked: Team 1's 9-point question showed a nearly uniform stress contour where failure was expected; our Figure 15 (report p. 21) also has a large region at one colour.

**Key idea.** The red region sits at about 136 MPa because our material cannot carry more than its initial yield stress: it softens. So every yielded region shows nearly the same von Mises stress, and the contour saturates. Von Mises stress is therefore a poor picture of where damage is growing; plastic strain shows that better. The high stress at the fixed faces is partly real (bending is largest at the arm roots) and partly a numerical singularity at the edges of a fully fixed face.

**Explanation.**

1. **The general concept.**
   - In a hardening material, the most strained point has the highest stress. In a **softening** material the stress after yield is **at or below** the initial yield stress, so all yielded points look alike on a stress contour.
   - **Stress singularity (Background):** at the edge of a fully fixed face, or at a sharp re-entrant corner, the elastic stress is theoretically infinite. The computed value rises every time the mesh is refined. Such points are excluded when reading results.
   - **Nodal averaging:** contour plots average element stresses at shared nodes, which smooths peaks.
2. **The equations.** Von Mises stress q = √(3/2 s:s). The yield condition q ≤ σ_y(ε̄_p), with σ_y ≤ 136.06 MPa for our study point. Bending stress in an arm ≈ M·c/I, largest where the bending moment M is largest, at the support.
3. **How it works: reading Figure 15.** The legend runs from 1.48 to 136.06 MPa (report p. 21, Figure 15; nodal averaged). The red band (about 121–136 MPa) covers the R10 fillet, the bore and its ligament, parts of both arms, and regions near the mounting faces.
4. **In our project.**
   - The contour maximum (136.06 MPa nodal) and the element maximum (136.0 MPa, numbers.json: BrUsermatPeakStress) both equal the flow stress at first yield (136.06 MPa, numbers.json: ClStudyFlowStress). The report says 136.1 MPa (report p. 21), the same value rounded.
   - **R10 fillet first:** in the elastic run the fillet has the highest real stress: 4.14 MPa/kN maximum principal and 3.788 MPa/kN von Mises (`zones_uy_2026-11-18/README.md`; numbers.json: ClFilletVM). First plastic strain appears there at UY = 0.55 mm (`zones_uy_2026-11-18/README.md`). This is what we expect at a re-entrant fillet where the two arms meet.
   - **Fixed faces:** the mounting-face corners are singular and were excluded from the zone results (`zones_uy_2026-11-18/README.md`). The support corner gives 3.711 MPa/kN, close to the fillet value, but it would keep rising with refinement (complete-study-guide.md §47).
   - **After the peak** the plastic strain grows mainly in the bore, the ligament and the fillet band; the upper bore reaches 0.186 at 2 mm (`zones_uy_2026-11-18/README.md`).

**Worked number.** First yield at the fillet: P = σ_y/k_vm = 136.06/3.788 = **35.9 kN** (numbers.json: ClFirstYieldkN). The figure is at the peak, 100.5 kN, about 2.8 times that load, so a large region has yielded by then.

**Exam answer: write this.** (about 400 words)

*What it shows.* Figure 15 is the von Mises stress in the JC-PINN bracket at the peak reaction (100.5 kN, UY = 1.150 mm), on the 5 mm mesh in MAPDL 2024 R1. The scale runs from 1.48 to 136.06 MPa; a large region is red.

*Why so much is at one value.* Our material softens: its flow stress is highest at first yield (136.06 MPa at the study point) and falls with plastic strain. So no point can exceed about 136 MPa, and every yielded point sits between about 120 and 136 MPa. The colour scale saturates. This is the expected picture for a softening material, not an error. It does mean that a von Mises contour hides where the damage is concentrating.

*R10 fillet.* In the elastic run, the R10 crotch fillet has the highest real stress (3.788 MPa/kN von Mises; 4.14 MPa/kN maximum principal). So it yields first, at about 35.9 kN (136.06/3.788), at UY ≈ 0.55 mm. That is reasonable: the fillet is a re-entrant corner where the two arms meet and bend.

*Fixed faces.* Two causes. (1) Real: the arms bend like cantilevers, and the bending moment is largest at their roots near the supports. (2) Numerical: the edges and corners of a fully fixed face are stress singularities; their value keeps rising with mesh refinement. We excluded these corners from the zone results. In reality bolts and a flexible rib would relieve them.

*Is it reasonable?* Yes for this model and these boundary conditions, but the plot alone is not enough. Better outputs are: the equivalent plastic strain (SVAR1), which shows strain localising at the loaded half of the bore (0.12 at 2 mm, 0.32 on the finer mesh); and the maximum principal stress S1, which drives cracks.

*Sketch (describe in words):* the bracket outline with the bore at the lower left; shaded bands at the fillet, around the bore and at the arm roots; a cross marking the fixed-face corners as "singular, excluded".

*Conclusion.* The saturated contour is what a softening law produces. The fillet yields first, as expected. High values at the fixed faces are partly bending and partly a singularity. Plastic-strain and S1 plots should be read alongside it.

**Common mistakes / what the examiner looks for.**
- Reading the maximum at a fixed corner as the critical stress.
- Not explaining why the maximum equals the flow stress.
- Claiming the red region is "where it will fail". Failure starts where plastic strain localises or where a crack opens.

**Likely follow-up.**
- *How would you show that the support stress is a singularity?* Refine the mesh: a singular value keeps rising (the 2.5 mm mesh raised the peak nodal stress per kN by 26 %; complete-study-guide.md §47); a real stress converges.
- *Which plot would you add?* EQPS (SVAR1) and S1 at the peak and at 2 mm.

---

<a id="q18"></a>
### Q18. Figure 13 shows predicted curves at 300 °C, where you have no data, and a 200 °C, 10⁻⁵ s⁻¹ curve that falls almost to zero. Are these reasonable?  [4 marks · Likelihood: Medium]
Why it may be asked: Figure 13 (report p. 20) shows extrapolated curves; Chapter 7 admits "predictions up to 300 °C are unverified" (report p. 26).

**Key idea.** The 300 °C curves are **unvalidated extrapolation**: there are no data above 200 °C, and our selected model has no physics penalty (λ = 0) to guide it there. The 200 °C, 10⁻⁵ s⁻¹ curve is learned from **one** irregular training case (case 60). Both have a physically plausible trend (hotter and slower is weaker), but neither can be trusted quantitatively.

**Explanation.**

1. **The general concept.** **Interpolation** predicts between training conditions; **extrapolation** predicts outside them. Neural networks are reliable only near their data. Outside it, their output is shaped by the architecture and the regularisation, not by evidence.
2. **The equations.** T* = (T − 30)/570: 0.298 at 200 °C and 0.474 at 300 °C (complete-study-guide.md §10). Equation 1's thermal factor [1 − T*ᵐ] keeps falling smoothly with T*, so the backbone predicts weaker material at 300 °C. The network output δ is unconstrained there.
3. **How it works.** The USERMAT sets range flag 4 for 200 < T ≤ 300 °C, so any ANSYS use is visible (`umat/README.md`).
4. **In our project.**
   - At φ = 4 %, 10⁻⁴ s⁻¹, the model gives 67.60 MPa at the first strain and 4.28 MPa at 0.0999 at 300 °C (complete-study-guide.md §27.3, recomputed from `equation.json`).
   - The 200 °C, 10⁻⁵ s⁻¹ curve at φ = 4 % falls from 108.03 to 6.13 MPa (same source). The only training case at this condition, case 60, falls to about 0.06 of its starting stress (report p. 14).
   - Hiding case 60 gave the hardest group error: 17.1 MPa for the JC-PINN (report p. 19, Figure 11; complete-study-guide.md §25.2).
   - In 200–300 °C, 2.5 % of the checked points have the wrong density sign; there are none in the data region (`docs/spec.md` §8).
   - Errata: two notes in the locked files say that 300 °C "follows Equation 1 through the physics term". That is wrong for λ = 0; the correction is in `reports/jc_pinn_20261107/ERRATA.md`.

**Worked number.** T* at 300 °C = (300 − 30)/570 = **0.474**, outside the data's maximum of 0.298.

**Exam answer: write this.**
1. 300 °C has no data, and λ = 0 means no physics penalty acts there. The curve is shaped only by the Equation 1 backbone and the smooth network: unvalidated extrapolation.
2. Its trend (lower and steeper than 200 °C) is plausible, since metals weaken with temperature, but its values (67.6 → 4.3 MPa at 10⁻⁴ s⁻¹) are not evidence.
3. The 200 °C, 10⁻⁵ s⁻¹ curve rests on one irregular training case (case 60, which falls to 0.06 of its start). Hiding it gives our worst group error, 17.1 MPa.
4. In ANSYS such points get flag 4; they are flagged, not clamped.
5. Use: only between 30 and 200 °C. Anything above needs new data, which will not be added (decision D3).

**Common mistakes / what the examiner looks for.**
- Saying "the physics loss makes 300 °C reliable". λ = 0; there is no physics loss.
- Not mentioning that the 200 °C/10⁻⁵ condition has a single case.

**Likely follow-up.**
- *Why plot it at all?* To show what the model does outside the data, honestly marked as "no data" (dashed).
- *What would make extrapolation safer?* A physics term that is correct at high temperature, or data there.

---

<a id="q19"></a>
### Q19. Explain Figure 5: why is Equation 1 off by 39.7 MPa for case 60, by 11.8 MPa for case 2, but only 1.7 MPa for case 46?  [4 marks · Likelihood: Medium]
Why it may be asked: Figure 5 (report p. 13) shows a strongly irregular curve (case 60) and large misfits; Team 5's 9-point question was about irregular, spiky curves.

**Key idea.** Equation 1 is a product of separate factors, so it gives **every condition the same curve shape** (the end stress is 0.476 of the start). Case 46 happens to have nearly that shape, so the fit is good. Case 2 softens less (0.71) and case 60 much more (0.06), so Equation 1 is too steep for case 2 and far too shallow for case 60. This is a limit of the separable form, not a fitting error.

**Explanation.**

1. **The general concept.** A **separable** law, σ = f(ε)·g(ε̇)·h(T)…, can move a curve up or down with conditions but cannot change its shape (Q24).
2. **The equation.** σ_JC(ε₂)/σ_JC(ε₁) = (A − Bε₂ⁿ)/(A − Bε₁ⁿ) for every condition. With the calibrated constants, σ(0.0999)/σ(0.0002) = **0.476** (complete-study-guide.md §13; recomputed from `equation_only.json`).
3. **How it works.** The least-squares fit chooses one shape that is a compromise over all 36 training curves. Curves whose own shape is near the compromise fit well; the others do not.
4. **In our project.**
   - Case 2 (30 °C, 10⁻⁵ s⁻¹): the data end/start ratio is about 0.71 (report p. 14); Equation 1 falls too fast → off by 11.8 MPa (report p. 13).
   - Case 46 (100 °C, 10⁻³ s⁻¹): nearly the compromise shape → off by only 1.7 MPa.
   - Case 60 (200 °C, 10⁻⁵ s⁻¹): falls to about 0.06 of its start, with a collapse near ε ≈ 0.05, small oscillations and a small upturn near the end (report p. 14) → off by 39.7 MPa.
   - Even fitting A − Bεⁿ to each curve separately leaves 0.84 MPa on average and 8.65 MPa for case 60 (`improvement_screen.json`: curve_family_floor). A per-curve cubic reaches 0.30 MPa (report p. 20).
   - The JC-PINN's correction exp(δ) changes the shape with conditions, which is why it reaches 0.439 MPa on the test set (numbers.json: TestMean).
   - Case 60 is the only case at its condition and stays in training; why it collapses is unknown (open question Q2).

**Worked number.** Calibrated Equation 1 at 30 °C, 10⁻⁵ s⁻¹, ρ = 2700, G = 25300: 148.31 MPa at ε = 0.0002 and 70.56 MPa at 0.0999, ratio **0.476**. The data range from 0.71 (30 °C, 10⁻⁵) to 0.06 (case 60) (complete-study-guide.md P2–P3; report p. 14).

**Exam answer: write this.**
1. Equation 1 is separable: the rate, temperature, G and porosity factors cancel in the ratio σ(ε₂)/σ(ε₁), so every condition has the same shape (end/start = 0.476 with our constants).
2. The data's shapes vary: end/start 0.71 at 30 °C, 10⁻⁵ s⁻¹; 0.20 at 200 °C, 10⁻⁴ s⁻¹; 0.06 for case 60.
3. Case 46 is near the compromise shape → 1.7 MPa. Case 2 softens less → Equation 1 too steep, 11.8 MPa. Case 60 collapses → Equation 1 far too shallow, 39.7 MPa.
4. Case 60 is irregular (collapse, oscillation, small upturn) and is the only case at its condition; its cause is unknown.
5. The neural correction exp(δ) lets the shape change with conditions: test error 0.439 MPa against 7.37 MPa for Equation 1 alone.

**Common mistakes / what the examiner looks for.**
- Calling it "bad fitting". It is the form of the law.
- Treating case 60's wiggles as physics. We do not know their cause; they may be numerical.

**Likely follow-up.**
- *Should case 60 be removed as an outlier?* We kept it: the data set is complete as supplied (decision S1), and removing it would hide the hardest condition.
- *Could a temperature-dependent B and n fix the shape?* We screened an extended backbone; it did not beat the locked model (score 6.02 against 4.166; complete-study-guide.md §29).

---

# 5. The constitutive law

Five teams were asked about their law: "Write and describe the JC model", "Why JC instead of a polynomial?", or "Compare with Hall–Petch / Taylor".

<a id="q20"></a>
### Q20. Write and explain Equation 1, term by term.  [4 marks · Likelihood: High]
Why it may be asked: Team 1 was asked "Write and describe the Johnson–Cook model"; Team 4 "State the underlying reason for the selected constitutive law"; our Equation 1 is on report p. 9 and its constants on p. 14.

**Key idea.** Equation 1 is our modified Johnson–Cook law. It multiplies five factors: a softening strain term, a strain-rate term, a temperature term, a shear-modulus term and a porosity term. It differs from the classic law by the **minus sign** (our curves soften) and by the two extra factors for G and porosity.

**Explanation.**

1. **The general concept (Background).** The classic Johnson–Cook (JC) law (Johnson and Cook, 1983) gives the flow stress as a product: strain hardening × strain-rate hardening × thermal softening. It is popular because it has few constants and is built into most FE codes.
2. **The equation.**

   **σ_JC = [A − Bεⁿ] · [1 + C ln ε̇*] · [1 − T*ᵐ] · [G/G₀]^q · [1 − φ]^r**

| Symbol | Meaning | Value or definition | Unit |
|---|---|---|---|
| ε | strain: total axial strain E11 (decision M4) | 0.0002–0.0999 | – |
| A | stress at zero strain, reference conditions | 148.77 (fitted) | MPa |
| B, n | softening modulus and exponent | 526.23, 0.828 (fitted) | MPa, – |
| ε̇* = ε̇/ε̇₀ | strain-rate ratio; ε̇₀ = 10⁻⁵ s⁻¹ (slowest data rate) | 1, 10, 100 | – |
| C | rate sensitivity | 0.0292 (fitted) | – |
| T* = (T − T_r)/(T_M − T_r) | homologous temperature, T_r = 30 °C, T_M = 600 °C, clipped at 0 | 0, 0.123, 0.298 | – |
| m | thermal exponent | 1.11 (fitted) | – |
| G/G₀ | shear-modulus ratio, G₀ = 25300 MPa | 1, 0.97, 0.9215 | – |
| q | modulus exponent | 0.717 (fitted) | – |
| φ = 1 − ρ/2700 | porosity | 0, 3, 7.85 % | – |
| r | porosity exponent | 0 (at its bound) | – |

   (Constants: report p. 14; numbers.json: EqA, EqB, Eqn, EqC, Eqm, Eqq, Eqr. Fixed values: decision M2.)

3. **How it works.**
   - **[A − Bεⁿ]:** the minus sign makes the stress fall with strain: d/dε(A − Bεⁿ) = −nBεⁿ⁻¹ < 0. We wrote B = Aβ/0.1ⁿ with β ≤ 0.99, so A − Bεⁿ ≥ 0.01A > 0 for every ε ≤ 0.1 (`configs/jc_pinn.json`).
   - **[1 + C ln ε̇*]:** faster loading raises the stress; with ε̇₀ = 10⁻⁵ s⁻¹, ln ε̇* ≥ 0 in the data.
   - **[1 − T*ᵐ]:** hotter is weaker; T* = 0 at 30 °C (the lowest data temperature) and would be 1 at the 600 °C melting reference.
   - **[G/G₀]^q:** a stiffer matrix is stronger (q ≥ 0).
   - **[1 − φ]^r:** more pores, less strength (r ≥ 0). Since 1 − φ = ρ/2700, this is a density factor.
   - The bounds C, q, r ≥ 0 force the physically expected signs; without the bound, the fit gave r = −0.027 (complete-study-guide.md §11).
4. **In our project.** Fitted by bounded least squares from 8 starting points on the 36 training cases (report p. 12). Alone it gives 7.37 MPa test error (numbers.json: TestEq); it is the backbone of the JC-PINN.

**Worked number.** At the study point (100 °C, 10⁻⁴ s⁻¹, ρ = 2592, G = 24541) and ε = 0.05: strain 148.77 − 526.23 × 0.05^0.828 = 104.66 MPa; rate 1 + 0.0292 × ln 10 = 1.0673; temperature 1 − (70/570)^1.113 = 0.9032; modulus 0.97^0.717 = 0.9784; porosity 0.96⁰ = 1. Product: **σ_JC = 98.71 MPa** (recomputed from `equation_only.json`; complete-study-guide.md §12). The JC-PINN gives 99.39 MPa at the same point.

**Exam answer: write this.**
σ_JC = [A − Bεⁿ][1 + C ln ε̇*][1 − T*ᵐ][G/G₀]^q[1 − φ]^r
1. [A − Bεⁿ]: strain term with a **minus** sign, because every supplied curve softens; ε = total strain E11. A = 148.77 MPa, B = 526.23 MPa, n = 0.828.
2. [1 + C ln ε̇*]: rate term, ε̇* = ε̇/10⁻⁵ s⁻¹ (the slowest data rate); C = 0.0292.
3. [1 − T*ᵐ]: thermal softening, T* = (T − 30)/(600 − 30), 30 °C the lowest data temperature, 600 °C the melting reference; m = 1.11.
4. [G/G₀]^q: shear-modulus factor, G₀ = 25300 MPa; q = 0.717.
5. [1 − φ]^r: porosity factor, φ = 1 − ρ/2700; r went to 0.
6. Bounds: B = Aβ/0.1ⁿ (β ≤ 0.99) keeps the strain term positive; C, q, r ≥ 0 keep the signs physical.
7. Differences from classic JC: minus sign, the G and φ factors, and ε is total strain.

**Common mistakes / what the examiner looks for.**
- Writing A + Bεⁿ (the classic form). Ours has a minus sign; say why.
- Mixing up ln (natural log in Equation 1) and log₁₀ (the network's input).
- Quoting the JC-PINN's internal constants (A = 87.72) as "the" constants (Q26).

**Likely follow-up.**
- *Why T_M = 600 °C?* It is the melting reference from the user's notes (decision M2). Background: the Al–Si eutectic is at 577 °C, so 600 °C is close to the melting range of Al–Si alloys.
- *Why ε̇₀ = 10⁻⁵?* It is the slowest rate in the data, so ln ε̇* ≥ 0 and the rate factor is 1 at the slowest rate.

---

<a id="q21"></a>
### Q21. Why JC × neural network, rather than a polynomial, a plain MLP or Equation 1 alone?  [4 marks · Likelihood: High]
Why it may be asked: Team 6 was asked "Why JC instead of a regular polynomial?" and Team 2 "What polynomial degree is needed?"; our report says "A cubic gave 0.30 MPa" (report p. 20), which invites the question.

**Key idea.** Equation 1 alone is interpretable but cannot change the curve shape (7.37 MPa test error). A plain network fits closely but has no physical structure and did twice as badly on unseen temperature/rate groups. A global polynomial needs many terms, has no physical meaning and extrapolates badly. Equation 1 × exp(δ) keeps named physical terms and lets a small network correct the shape.

**Explanation.**

1. **The general concept.** Three families of constitutive models:
   - **Physics-based (white box):** a law like JC; few constants, physical meaning, safe trends, limited flexibility.
   - **Data-driven (black box):** a polynomial or neural network; flexible, but no meaning and risky outside the data.
   - **Hybrid (grey box):** a physics law plus a learned correction. Ours.
2. **The equations.**
   - JC-PINN: σ̂ = σ_JC · exp(δ(T, log₁₀ε̇, ρ, G, ε)).
   - A full polynomial of degree p in k variables has C(k + p, p) terms. For k = 5 inputs: degree 2 → 21 terms, degree 3 → **56** terms.
3. **How it works.**
   - Start from Equation 1 (zero last layer, so the untrained model *is* Equation 1).
   - The network learns only what Equation 1 misses, mainly the change of shape with condition.
   - exp(δ) keeps the stress positive.
4. **In our project.**

| Model | Test error (37 cases) | Unseen T/rate groups | Source |
|---|---:|---:|---|
| Equation 1 alone | 7.37 MPa | 13.95 MPa | numbers.json: TestEq, EqGroups |
| **JC-PINN** | **0.439 MPa** | **6.235 MPa** | numbers.json: TestMean, SelGroups |
| Same network without Equation 1 (control) | 0.338 MPa | 5.629 MPa | numbers.json: CtrlTest, CtrlGroups |
| Plain MLP, 2 Nov | 0.143 MPa | 11.90 MPa | numbers.json: SingleTest, SingleGroups |

   - **Polynomials.** A cubic fitted *to each curve separately* reaches 0.30 MPa (report p. 20; numbers.json: FloorCubicMean), against 0.84 MPa for A − Bεⁿ per curve. So a single curve needs roughly cubic flexibility in strain. But one polynomial over all five inputs would need 56 terms, could go negative, and would have no physical sign guarantees. Teams 5 and 12 last year show the risk: their quadratic's constant term (about 429 MPa) disagreed with their stated yield strength.
   - **Honest point:** the control without Equation 1 was more accurate (Q34). Equation 1 gives interpretability and structure, not accuracy.

**Worked number.** Polynomial terms for 5 inputs: degree 3 → C(8, 3) = **56**; degree 2 → C(7, 2) = 21. Our network has 385 parameters, but they are smoothed by weight decay and built on a physical backbone.

**Exam answer: write this.**
1. Equation 1 alone: named, physical constants, but separable, so it cannot change curve shape: test error 7.37 MPa (Figure 5: case 60 off by 39.7 MPa).
2. A plain MLP fits the random split best (0.143 MPa) but has no physics and about twice our error on unseen temperature/rate groups (11.90 vs 6.235 MPa).
3. A global polynomial: a cubic in 5 inputs has 56 terms, no physical meaning, no guaranteed signs or positivity, and extrapolates badly. Per curve, a cubic reaches 0.30 MPa, which shows the shape needs about cubic flexibility, but as a material law it would be unsafe in FE.
4. JC × exp(δ): starts as Equation 1 (zero last layer), keeps positive stress and named trends, and the small network corrects the shape: 0.439 MPa test, 17 times better than Equation 1 alone.
5. Honest note: the same network without Equation 1 was slightly better (0.338 MPa), so Equation 1's value here is interpretability.

**Common mistakes / what the examiner looks for.**
- Claiming the hybrid is the most accurate. It is not.
- Not giving a number for the polynomial argument.

**Likely follow-up.**
- *So what is the minimum polynomial degree for our curves?* Per curve, degree 3 in strain gave 0.30 MPa (A − Bεⁿ gave 0.84). Across conditions, cross terms are also needed.
- *Why not just use the control?* Choosing it after seeing the test would break the protocol; it is reported instead (Q34).

---

<a id="q22"></a>
### Q22. Why did the porosity exponent r go to its lower bound of 0? Does that mean porosity has no effect?  [4 marks · Likelihood: High]
Why it may be asked: our report says "r = 0. The porosity exponent reached its lower bound" (report p. 14), in a project about porosity.

**Key idea.** No. The data do show a porosity effect: in all 72 matched pairs, lower density gives lower stress. But the effect is tiny, about 0.3 MPa, while Equation 1's overall misfit is about 10 MPa. Least squares could not resolve it and pushed r to its bound of 0. The correction network, which sees density as an input, captured it instead (0.31 % against 0.34 % in the data).

**Explanation.**

1. **The general concept.** In least-squares fitting, a parameter is only **identifiable** if changing it changes the fit noticeably compared with the remaining error. A small real effect can be lost under a larger misfit.
2. **The equation.** The porosity factor (1 − φ)^r gives a fractional stress change of (1 − φ)^r − 1 ≈ r ln(1 − φ). Over φ = 0 → 7.85 %, ln(0.9215) = −0.0818.
3. **How it works.**
   - With bounds r ≥ 0, the best fit sat at r = 0. Without the bound, the fit gave r = −0.027 (more pores, *higher* stress), which is unphysical (complete-study-guide.md §11).
   - The data imply r ≈ 0.041 (numbers.json: PorImpliedR).
4. **In our project.**
   - Data: 72 pairs that differ only in density; lower density gives lower stress in all 72 (numbers.json: PorPairs; report p. 19).
   - Size: 0.34 % (0.30 MPa) from φ = 0 to 7.85 %; 0.25 % at 30 °C, 0.30 % at 100 °C, 0.53 % at 200 °C (numbers.json: PorData, PorMPa; report p. 19).
   - JC-PINN: 0.31 %, same sign in all 72 pairs, correlation 0.97 over the 24 full-range pairs (numbers.json: PorModel, PorFullCorr).
   - Inside the JC-PINN, r = 2 × 10⁻⁵ (numbers.json: Pinnr): the network carries the effect.

**Worked number.** With the implied r = 0.041: (0.9215)^0.041 − 1 = exp(0.041 × (−0.0818)) − 1 = **−0.34 %**, which matches the data's 0.34 %. A 0.3 MPa signal under a 10 MPa misfit is about 3 % of the error.

**Exam answer: write this.**
1. r went to 0 because the density effect in the data is tiny: 0.34 % (0.30 MPa) over φ = 0–7.85 %.
2. Equation 1 alone misfits by about 10 MPa (it cannot change curve shape), so least squares cannot resolve a 0.3 MPa effect; the bound r ≥ 0 stopped it going negative (unbounded fit: r = −0.027, unphysical).
3. The data imply r ≈ 0.041: (0.9215)^0.041 − 1 = −0.34 %.
4. Porosity does have an effect: in all 72 density-only pairs, lower density gave lower stress.
5. The network, which sees density, reproduces it: 0.31 %, same sign in all 72 pairs, correlation 0.97.
6. And in a real part G also falls with porosity, which matters far more (Q29, Q37).

**Common mistakes / what the examiner looks for.**
- Saying "r = 0 proves porosity is harmless".
- Not knowing the implied value 0.041.

**Likely follow-up.**
- *Why not fix r = 0.041?* It would barely change Equation 1's error, and the selected model already carries the effect through δ.
- *Does r = 0 mean the JC-PINN ignores density?* No; density is one of the network's five inputs.

---

<a id="q23"></a>
### Q23. Your selected model has λ = 0. Is the JC-PINN really a physics-informed neural network?  [4 marks · Likelihood: High]
Why it may be asked: our report says "The equation stays in the calculation even though the model we selected uses no extra physics penalty" (report p. 8) and lists the λ values tried (report p. 12).

**Key idea.** Partly. A classic PINN puts physics into the **loss** (λ > 0). We tested that, with two kinds of residual at 4,096 collocation points, but the training-only selection chose λ = 0. Physics still enters through the **architecture**: the model is Equation 1 times a correction and starts as exactly Equation 1. The most precise name is an **equation-backbone (grey-box) hybrid**; JC-PINN is the project name.

**Explanation.**

1. **The general concept (Background).** A physics-informed neural network (PINN; Raissi, Perdikaris and Karniadakis, 2019) is trained on a loss with two parts:

   L = L_data + λ L_physics.

   L_physics is the residual of the governing equation, evaluated at **collocation points**: input locations where no measurement is needed, only "obey the equation here". Physics can also enter as a **hard constraint**, built into the model's form.
2. **The equations (ours).**
   L = (1/N)Σ((σ̂ − σ)/s_y)² + λ(1/M)ΣR² + (α/N)ΣW².
   - Level residual: R = δ (stay close to Equation 1).
   - Trend residual: R = ∂δ/∂z for z = T, log₁₀ε̇, ρ, G (match Equation 1's sensitivities; leave the strain shape free).
   - N = 4,320 training points; M = 4,096 Sobol collocation points over 30–300 °C; s_y = 27.376 MPa; α = 1 (`docs/spec.md` §6).
3. **How it works.** We tried 14 settings: no penalty; level with λ = 10⁻³, 10⁻², 10⁻¹; trend with λ = 10⁻⁴, 10⁻³, 10⁻²; each with frozen or jointly trained constants (report p. 12). The balanced score picked **λ = 0 with joint constants** (score 4.166); the best penalty scored 4.42 (report p. 14).
4. **In our project.**
   - Why the penalty did not help: Equation 1 is about 10 % off in level and has the wrong shape at hot or slow conditions, so pulling the model towards it moves predictions away from the data (complete-study-guide.md §21).
   - What remains physics-informed: the backbone, the zero start, the bounded constants with physical signs.
   - Consequence: nothing constrains the model above 200 °C (ERRATA.md).

**Worked number.** 14 settings = 7 physics options × 2 constant modes; 504 fits = 14 × 12 splits × 3 seeds, in 37 minutes (numbers.json: Settings, RunMinutes; complete-study-guide.md §20.3).

**Exam answer: write this.**
1. A classic PINN minimises L = L_data + λL_physics, with the residual of the governing equation at collocation points.
2. We tested this: level (R = δ) and trend (R = ∂δ/∂conditions) residuals at 4,096 Sobol points (30–300 °C), λ from 10⁻⁴ to 10⁻¹: 14 settings.
3. The training-only score selected λ = 0 (score 4.166; best penalty 4.42); every stronger penalty was worse.
4. Reason: Equation 1 is ~10 % off and has the wrong shape, so a penalty pulls the model away from the data.
5. Physics still enters by architecture: σ̂ = σ_JC·exp(δ), starting as Equation 1, with sign-bounded constants.
6. So it is best called an equation-backbone hybrid (physics by structure, not by loss). It is not a PDE (equilibrium) PINN.

**Common mistakes / what the examiner looks for.**
- Claiming "the physics loss improved accuracy".
- Hiding λ = 0.

**Likely follow-up.**
- *When would a physics penalty help?* When the governing equation is right where the data are missing.
- *What are collocation points?* Input points without stress data where only the residual is evaluated.

---

<a id="q24"></a>
### Q24. Show that Equation 1 gives the same curve shape at every temperature and strain rate. Why does that matter?  [4 marks · Likelihood: Medium]
Why it may be asked: our report says Equation 1 "gives it the same shape each time" (report p. 5) and that this is "its main limitation" (report p. 8).

**Key idea.** Because Equation 1 is a product of separate factors, the ratio of the stresses at two strains depends only on the strain term. Temperature, rate, G and porosity cancel. So every condition has the same shape (end/start = 0.476), while the data's shapes range from 0.71 to 0.06. This is why a correction network is needed.

**Explanation.**

1. **The general concept.** A function is **separable** if it is a product of functions of one variable each: f(x, y) = g(x)h(y). Changing y then only rescales the curve in x.
2. **The equation.**

   σ_JC(ε₂)/σ_JC(ε₁) = [A − Bε₂ⁿ]/[A − Bε₁ⁿ] · (all other factors cancel).

3. **How it works.** The non-strain factors depend on T, ε̇, G and φ but not on ε. In the ratio they appear on top and bottom and cancel. So the *normalised* curve σ(ε)/σ(ε₁) is identical for every condition.
4. **In our project.** With the calibrated constants, σ(0.0999)/σ(0.0002) = 0.476 for every condition (complete-study-guide.md §13). The data give 0.71 at 30 °C, 10⁻⁵ s⁻¹; 0.20 at 200 °C, 10⁻⁴ s⁻¹; 0.06 for case 60 (report p. 14). An extended backbone (B and n depending on T and rate) was screened and did not beat the locked model (score 6.02 against 4.166; complete-study-guide.md §29).

**Worked number.** σ(0.0999) = 148.77 − 526.23 × 0.0999^0.828 = 70.56 MPa; σ(0.0002) = 148.31 MPa; ratio = **0.476** (recomputed from `equation_only.json`).

**Exam answer: write this.**
1. σ_JC(ε₂)/σ_JC(ε₁) = (A − Bε₂ⁿ)/(A − Bε₁ⁿ): the rate, temperature, G and porosity factors cancel.
2. So conditions can only scale the curve up or down; the shape is fixed.
3. Ours: end/start = 0.476 at every condition.
4. Data: 0.71 (30 °C, 10⁻⁵ s⁻¹) down to 0.20 (200 °C, 10⁻⁴) and 0.06 (case 60): the shape changes strongly with condition.
5. Hence Equation 1 alone misses by 7.37 MPa on the test set; exp(δ) lets the shape vary (0.439 MPa).

**Common mistakes / what the examiner looks for.**
- Saying "JC cannot fit softening". It can soften (minus sign); it cannot change the *amount* of softening with condition.

**Likely follow-up.**
- *Is the classic JC law also separable?* Yes; the same limit applies to it.
- *How else could you fix it?* Make B and n depend on T and rate (tried, no gain), or use a correction network (chosen).

---

<a id="q25"></a>
### Q25. Compare your model with Hall–Petch and Taylor hardening.  [4 marks · Likelihood: Medium]
Why it may be asked: Teams 4 and 11 were asked to compare their ML equation with Hall–Petch and Taylor; our model has a microstructure-linked term ([G/G₀]^q, [1 − φ]^r) that can be compared in the same way.

**Key idea.** Hall–Petch links strength to grain size, and Taylor links it to dislocation density; neither variable is in our data. But Taylor's law also says that strength scales with the shear modulus, σ ∝ G. Our fitted G exponent (q = 0.717 alone, 0.911 inside the JC-PINN; about 0.69 implied by the data) is of the same order as Taylor's exponent of 1. Our porosity exponent (r ≈ 0.041 implied, 0 fitted) is much weaker than any simple load-bearing-area estimate.

**Explanation.**

1. **The general concept (Background).**
   - **Hall–Petch:** σ_y = σ₀ + k_y d^(−1/2). Grain boundaries block dislocations, so smaller grains (d) mean higher yield stress.
   - **Taylor hardening:** τ = αGb√ρ_d, so σ = Mαμb√ρ_d. More dislocations (density ρ_d) means more obstacles and a higher flow stress; it is proportional to the shear modulus G (μ).
     - α: a constant of about 0.2–0.5; b: Burgers vector (about 0.29 nm for aluminium); M: Taylor factor (about 3.06 for FCC polycrystals). Background values, typical textbook figures.
2. **The equations, side by side.**

| Law | Microstructure variable | Exponent | Dependence on G |
|---|---|---|---|
| Hall–Petch | grain size d | −0.5 | via k_y |
| Taylor | dislocation density ρ_d | +0.5 | linear (q = 1) |
| Our Equation 1 | G | q = 0.717 (alone), 0.911 (in JC-PINN) | power law |
| Our Equation 1 | porosity, as 1 − φ = ρ/2700 | r = 0 fitted, 0.041 implied | – |

3. **How it works.** Comparing exponents tests whether a fitted law is physically sensible. Last year Team 4's d^−0.044 was far from Hall–Petch's −0.5, and Team 11's ρ^0.0213 far from Taylor's 0.5.
4. **In our project.**
   - q = 0.717 (numbers.json: Eqq) and 0.911 (numbers.json: Pinnq): both near Taylor's 1. G changes stress by 5.45 % over its range (report p. 19).
   - Porosity: the data's 0.34 % drop over φ = 0 → 7.85 % is far smaller than the 7.85 % a simple "less load-bearing area" estimate gives (Q37).
   - Softening: Taylor hardening predicts stress *rising* with strain as dislocations multiply. All our curves fall, so the data cannot come from simple Taylor hardening; why they soften is unknown (Q27).

**Worked number.** If stress scaled with G to the power 1 (Taylor), lowering G from 25,300 to 23,313.95 MPa (−7.85 %) would lower it by 7.85 %. Our data show 5.45 % (report p. 19), so the effective exponent is ln(1 − 0.0545)/ln(23,313.95/25,300) = (−0.0560)/(−0.0818) ≈ **0.69**, close to the fitted q = 0.717.

**Exam answer: write this.**
1. Hall–Petch: σ_y = σ₀ + k_y d^(−1/2), grain-boundary strengthening. Taylor: σ = Mαμb√ρ_d, dislocation-forest strengthening, proportional to G.
2. Our data contain neither grain size nor dislocation density, so neither law can be checked directly.
3. But Taylor predicts σ ∝ G (exponent 1). Our G exponent is 0.717 (Equation 1 alone) and 0.911 (inside the JC-PINN); the data imply about 0.69 (a 5.45 % stress drop for a 7.85 % G drop). Same order, physically sensible.
4. Our porosity exponent is tiny (r ≈ 0.041 implied, 0 fitted): far weaker than a load-bearing-area estimate (which would give 7.85 %).
5. Taylor hardening predicts rising stress with strain; all our curves soften, so the generator's physics is not simple dislocation hardening (unknown, open question Q2).

**Common mistakes / what the examiner looks for.**
- Inventing a grain size for our data.
- Forgetting that Taylor's law contains G.

**Likely follow-up.**
- *How would you add grain size?* As a sixth network input, with Hall–Petch as a backbone factor [1 + k(d^−½ − d₀^−½)]; it would need data that vary grain size.
- *Is LPBF AlSi10Mg fine-grained?* Background: rapid solidification gives a fine cellular structure, but we have no microscopy for our material.

---

<a id="q26"></a>
### Q26. Why are the constants inside the JC-PINN (A = 87.72 MPa) so different from the calibrated Equation 1 (A = 148.77 MPa)?  [4 marks · Likelihood: Low]
Why it may be asked: an examiner comparing our report (p. 14) with the model file could notice; a good test of understanding identifiability.

**Key idea.** When the constants and the network are trained together without a penalty, the split of the stress between them is **not unique**. A smaller A can be offset by a larger exp(δ), giving the same prediction. So the constants inside the JC-PINN are not material properties on their own; the calibrated Equation 1 constants are the ones to quote.

**Explanation.**

1. **The general concept.** A model is **identifiable** if its parameters can be determined uniquely from the data. If two parameter sets give the same predictions, the parameters are not identifiable, even if the predictions are excellent.
2. **The equation.** ln σ̂ = ln σ_JC(θ) + δ. Any change Δ in ln σ_JC can be cancelled by δ → δ − Δ.
3. **How it works.** Joint training moves θ and the network weights together. Weight decay keeps the network small but does not pin θ to the calibrated values.
4. **In our project.**

| Constant | Equation 1 alone | Inside the JC-PINN (mean of 5) | Source |
|---|---:|---:|---|
| A (MPa) | 148.77 | 87.72 | numbers.json: EqA, PinnA |
| B (MPa) | 526.23 | 424.64 | numbers.json: EqB, PinnB |
| C | 0.0292 | 0.0518 | numbers.json: EqC, PinnC |
| m | 1.11 | 2.74 | numbers.json: Eqm, Pinnm |
| q | 0.717 | 0.911 | numbers.json: Eqq, Pinnq |

   At the study point the backbone alone gives about 90 MPa at the start of the curve, and exp(δ) ≈ 1.52 lifts it to 136 MPa (complete-study-guide.md §26). The mean |δ| on the test set is 0.47 (numbers.json: DeltaMean).

**Worked number.** exp(0.466) = **1.59**: on average the correction multiplies Equation 1's backbone by about 1.6, so the network does real work.

**Exam answer: write this.**
1. With joint training and λ = 0, ln σ̂ = ln σ_JC(θ) + δ; a change in θ can be cancelled by δ, so θ is not identifiable.
2. Hence A = 87.72 MPa inside the JC-PINN against 148.77 MPa when Equation 1 is fitted alone; m 2.74 against 1.11.
3. Each member's constants only mean something with its own network (mean |δ| = 0.47, so exp(δ) ≈ 1.6 on average).
4. Quote the calibrated Equation 1 constants as the physical law; treat the JC-PINN constants as internal.
5. A physics penalty (λ > 0) or frozen constants would tie them to Equation 1; frozen scored slightly worse (4.24 vs 4.166).

**Common mistakes / what the examiner looks for.**
- Reporting the JC-PINN constants as measured properties.

**Likely follow-up.**
- *Can you average the five members' constants into one equation?* No; each set belongs to its own network.

---

# 6. Statements from our report

Last year he quoted a sentence from the report in quotation marks and asked for an explanation or justification, often with a sharp follow-up. These are the sentences in our report that he is most likely to pick.

<a id="q27"></a>
### Q27. "The strain term has a minus sign because every supplied history softens." Is a stress that falls from the very first point physical? What could cause it, and what can you not claim?  [9 marks · Likelihood: High]
Why it may be asked: the report states it on p. 9 and shows it in Figure 6 (p. 14). A stress–strain curve that falls from the start is the kind of "odd" result he challenged last year (Teams 2, 3 and 5).

**Key idea.** A normal tensile curve of a metal rises elastically, yields, and then **hardens**. Every one of our 73 curves instead starts at about 120–160 MPa and **falls**, with no elastic part. That is not what a simple metal test shows. Several mechanisms can cause softening (damage from pores, recovery at high temperature, necking if the stress is "engineering" stress, or the generator's own model), but we do not know which one the generator used. So we can model the softening faithfully, but we cannot claim it is the real behaviour of LPBF AlSi10Mg.

**Explanation.**

1. **The general concept (Background).** In a uniaxial tensile test of a ductile metal:
   - the stress rises linearly with strain (elastic, slope E);
   - it yields at σ_y;
   - it then **work-hardens**: dislocations multiply and tangle, so the *true* stress keeps rising;
   - the *engineering* stress (force ÷ original area) peaks at the ultimate tensile strength, when necking starts, and then falls.

   **Material softening** (true stress falling as plastic strain grows) can come from:
   1. **damage**: pores grow and join, so the load-bearing area falls (porous plasticity, Q11);
   2. **dynamic recovery or recrystallisation** at high temperature: dislocations rearrange or are swept away;
   3. **adiabatic heating** at high strain rates: the material heats itself (not relevant at our slow rates of 10⁻⁵–10⁻³ s⁻¹);
   4. **geometric softening**: if the reported stress is engineering stress after necking;
   5. **the simulation model itself**: a damage or softening law built into the generator, or a numerical artefact.
2. **The equation.** Our Equation 1 strain term: d/dε(A − Bεⁿ) = −nBεⁿ⁻¹ < 0, so the stress falls from the first point. In plasticity terms, the hardening modulus H = dσ_y/dε̄_p is negative.
3. **How it works: what the data show.**
   - All 73 curves end lower than they start (report p. 14).
   - The fall grows with temperature: end/start stress 0.71 at 30 °C, 10⁻⁵ s⁻¹; 0.20 at 200 °C, 10⁻⁴ s⁻¹; 0.06 for case 60 at 200 °C, 10⁻⁵ s⁻¹ (report p. 14).
   - At 30 °C, the faster rate softens more (end/start 0.49 at 10⁻³ s⁻¹ against 0.71 at 10⁻⁵ s⁻¹; complete-study-guide.md §7), so the curves of different rates cross.
   - None has an elastic loading segment (report p. 14).
4. **In our project.**
   - We followed the data: the minus sign in Equation 1 (report p. 5), H < 0 in the USERMAT, and a falling bracket force (Figure 14).
   - Consequences: localisation and mesh dependence (Q12), and the flow stress at first yield (136.06 MPa at the study point) is the highest stress the material can reach.
   - The cause is **open question Q2**: the generator's solver and constitutive model were never documented (`docs/open-questions.md`).

**Worked number.** At the study point the model falls from 136.06 to 75.41 MPa over ε̄_p = 0.0002 → 0.0999, a drop of **44.6 %**, with an average slope of −608 MPa (sensitivity_study_point.json; numbers.json: ClStudyFlowStress, SeSFinal).

**Exam answer: write this.** (about 420 words)

*What the statement means.* All 73 supplied Svm–E11 curves end at a lower stress than they start. To fit them, we changed the Johnson–Cook strain term from [A + Bεⁿ] to [A − Bεⁿ], whose slope −nBεⁿ⁻¹ is negative. The fall grows with temperature: the end/start ratio is 0.71 at 30 °C, 10⁻⁵ s⁻¹; 0.20 at 200 °C, 10⁻⁴ s⁻¹; and 0.06 for case 60. At 30 °C a faster rate softens more, so the curves cross. No curve has an elastic segment.

*Is it physical?* Not for a simple tensile test of a sound metal. There, the stress rises elastically, yields and work-hardens, because dislocations multiply and block each other (Taylor hardening). The true stress keeps rising; only the engineering stress falls after necking.

*What could cause it.* (1) Damage: in a porous alloy, pores can grow and join, reducing the load-bearing area, which porous-plasticity models (GTN) describe. (2) Dynamic recovery or recrystallisation at elevated temperature, which fits the larger fall at 200 °C and slow rates. (3) Geometric softening, if Svm is an engineering-type stress after necking. (4) A softening or damage law in the generator's model, or a numerical effect. Adiabatic heating is unlikely at 10⁻⁵–10⁻³ s⁻¹. The faster-softens-more trend at 30 °C does not fit simple recovery, so no single mechanism explains everything.

*What we cannot claim.* We do not know which solver or law produced the curves (open question Q2), and there are no experiments. So we cannot claim that real LPBF AlSi10Mg softens like this, that our 136 MPa initial yield is the real yield strength, or that the bracket's falling force is a real failure. We can claim only that our model reproduces the supplied simulations (0.439 MPa test error).

*Consequences for our work.* H < 0 makes the strain localise in the bracket, so the post-yield forces depend on the mesh (−9.8 % peak on halving the elements). The total-strain axis also had to be read as plastic strain (Q28).

*Sketch (describe in words):* two stress–strain sketches side by side: a normal curve (straight elastic line, yield, rising hardening curve, peak, fall after necking) and our curve (starts at about 136 MPa at the first point and falls smoothly, steeper at 200 °C).

*What we would do next.* Ask for the generator's description; compare with published tensile tests of LPBF AlSi10Mg; test coupons at 30–200 °C.

*Conclusion.* The minus sign is faithful to the data, but the physical cause of the softening is unknown, so all softening-driven results are model results, not material facts.

**Common mistakes / what the examiner looks for.**
- Inventing a confident mechanism. Say "possible causes" and "unknown".
- Forgetting that the curves have no elastic part.
- Not linking softening to its consequences (mesh dependence, no strength value).

**Likely follow-up.**
- *Would you expect the same in a test?* Background: at room temperature, tensile tests of metals normally show hardening before necking. We have no test of our own.
- *Could the curves be engineering stress?* Possibly; the data say only "Svm", and no generator documentation was seen.

---

<a id="q28"></a>
### Q28. "E11 is total axial strain … we treated E11 as equivalent plastic strain in the FE material." What error does this introduce?  [4 marks · Likelihood: High]
Why it may be asked: the report states this assumption on p. 7 and again in Chapter 7 (p. 26); an examiner who knows plasticity will see that total and plastic strain differ.

**Key idea.** Total strain = elastic strain + plastic strain. Our data have no elastic segment, so we could not subtract the elastic part, and we used E11 directly as the plastic strain. The elastic strain at yield is only about 0.002, so the curve is shifted by about 0.002 along the strain axis. That is small compared with the 0.1 range, but it changes the stress at a given plastic strain by roughly 1–2 MPa, which is larger than our 0.439 MPa test error.

**Explanation.**

1. **The general concept.** Small-strain plasticity splits the strain: ε = ε_e + ε_p, with ε_e = σ/E in uniaxial tension. A plasticity law is written as σ_y(ε̄_p), against **plastic** strain only. ANSYS's plasticity tables and our USERMAT both expect plastic strain.
2. **The equation.** ε_p = ε − σ/E. With σ ≈ 136 MPa and E = 65,279 MPa, ε_e ≈ 0.0021.
3. **How it works.** Using E11 as ε_p means the USERMAT's curve is the data curve shifted to the left by σ/E. At a given ε_p, the model's stress differs from the "correct" one by about |H| × σ/E.
4. **In our project.**
   - Decision M4: ε_p = E11 (`docs/decisions.md`); the elasticity comes from G and an assumed ν = 0.33 (report p. 7).
   - At the study point E = 65,279 MPa, σ at first yield = 136.06 MPa, and H is between −1,087 and −443 MPa (sensitivity_study_point.json).
   - Our grid starts at E11 = 0.0002, which is smaller than the elastic strain at yield (0.0021): so in the data, even the first point is already past yield.

**Worked number.** ε_e = 136.06/65,279 = **0.0021**. Stress shift ≈ |H| × ε_e: 1,087 × 0.0021 = 2.3 MPa near first yield, and 608 × 0.0021 ≈ **1.3 MPa** with the average slope. That is about 1–2 % of the stress, and larger than the 0.439 MPa model error.

**Exam answer: write this.**
1. Total strain ε = ε_e + ε_p; a plasticity law needs ε_p = ε − σ/E.
2. Our curves have no elastic segment, so E cannot be found from the data and ε_e cannot be subtracted; we set ε_p = E11 (decision M4) and added elasticity from G and an assumed ν = 0.33 (E = 65,279 MPa).
3. Size of the error: ε_e = 136/65,279 ≈ 0.002, so the curve is shifted by 0.002 in strain (2 % of the 0.1 range).
4. With H ≈ −600 to −1,100 MPa, the stress at a given plastic strain changes by about 1–2 MPa (1–2 %), more than our 0.439 MPa model error.
5. So it is a stated modelling approximation, not an identity. The fix: a confirmed E from the generator, then ε_p = E11 − Svm/E.

**Common mistakes / what the examiner looks for.**
- Saying "the elastic part is negligible". It is small in strain, but not in stress, because the curve is steep.
- Not giving a number.

**Likely follow-up.**
- *Why not subtract σ/E with E = 65,279?* E itself is assumed (ν is assumed), so the correction would mix two assumptions; we kept the user's decision M4 and stated it.
- *Does it affect the bracket stiffness?* No; the stiffness comes from E = 2G(1 + ν) (ratio 0.852 check).

---

<a id="q29"></a>
### Q29. "We used the Voigt upper bound, G = 25300(1 − φ) … It gives a lower estimate of how much porosity affects the bracket." Explain.  [4 marks · Likelihood: High]
Why it may be asked: the sentence is on report p. 7 and in Chapter 7 (p. 26); "upper bound" giving a "lower estimate" sounds contradictory at first.

**Key idea.** For a solid with empty pores, the Voigt (uniform-strain) rule G = G₀(1 − φ) gives the **highest possible** shear modulus for any pore shape. So it gives the **smallest possible drop** in stiffness. A smaller stiffness drop means a smaller predicted loss of bracket force. Real pores lower G faster, so the true porosity effect is probably larger than our −3.38 %. Hence "upper bound on G" → "lower estimate of the porosity effect".

**Explanation.**

1. **The general concept (Background).** Bounds for the stiffness of a two-phase mixture:
   - **Voigt (uniform strain):** the stiffnesses add by volume fraction: G ≤ (1 − φ)G_solid + φG_pore. With empty pores (G_pore = 0): **G ≤ G₀(1 − φ)**. This is the upper bound.
   - **Reuss (uniform stress):** the compliances add; with empty pores it goes to zero, so it is useless as a lower bound.
   - Tighter estimates for spherical pores: **Hashin–Shtrikman upper bound** G = G₀(1 − φ)/(1 + βφ), β = 0.879 here; **dilute spherical pores (Mackenzie 1950)** G = G₀(1 − 1.88φ) at ν = 0.33 (complete-study-guide.md §41.1).
2. **The equation.** D5: G(φ) = 25300(1 − φ) MPa (decision D5).
3. **How it works.**
   - Any real pore shape gives G below the Voigt line.
   - Irregular lack-of-fusion voids lower G more than round gas pores.
   - Our bracket's porosity effect comes mainly through G (Q37). So using the highest G gives the smallest effect.
4. **In our project.**
   - Why D5 was chosen: the data's three G levels fit it exactly (25300, 24541, 23313.95 MPa at φ = 0, 3, 7.85 %), and it keeps G inside the data range, so no extrapolation (decision D5).
   - Result with D5: φ 0 → 7.85 % lowers the stiffness by 7.85 %, the peak by 3.38 % and the force at 2 mm by 5.12 % (numbers.json: GphiStiffChangePct, GphiPeakChangePct, GphiFinalChangePct; report p. 21).
   - Careful wording: a bound on *elastic* stiffness is not a rigorous bound on a *nonlinear* peak force, so we say "a lower estimate under D5", not "a proven lower bound" (complete-study-guide.md §41.2).

**Worked number.** At φ = 4 %: Voigt 25300 × 0.96 = **24,288 MPa**; Hashin–Shtrikman 24,288/(1 + 0.879 × 0.04) = **23,463 MPa**; Mackenzie 25300 × (1 − 1.8785 × 0.04) = **23,399 MPa**. At 7.85 %, Mackenzie gives 21,569 MPa, below the data's lowest G (23,313.95), so it would need extrapolation.

**Exam answer: write this.**
1. With empty pores, the Voigt (uniform-strain) rule G = G₀(1 − φ) is the upper bound on shear modulus for any pore shape.
2. Every real pore shape gives a lower G; spherical pores (Mackenzie): G = G₀(1 − 1.88φ); irregular LPBF voids lower it even more.
3. So D5 gives the smallest possible stiffness loss, and therefore the smallest predicted porosity effect on the bracket.
4. With D5, φ 0 → 7.85 %: stiffness −7.85 %, peak −3.38 %, force at 2 mm −5.12 %. The real effect is probably larger: hence "a lower estimate".
5. We chose D5 because the data's G levels follow it exactly and it keeps G inside the data range.
6. Caution: it is an assumption, not a measurement, and an elastic bound is not a strict bound on the nonlinear peak.

**Common mistakes / what the examiner looks for.**
- Calling it "a lower bound on strength". It is an upper bound on *stiffness* that gives a lower *estimate* of the *effect*.
- Forgetting to say it is not measured (open question Q4).

**Likely follow-up.**
- *What would a measured G(φ) need?* Ultrasonic or resonance measurements of E and G on coupons of known porosity (open question Q4).
- *Why does G matter more than density?* In the data, G changes stress about 16 times more than density (Q37).

---

<a id="q30"></a>
### Q30. Explain the JC-PINN structure: σ = σ_JC·exp(δ), a 5–16–16–1 tanh network with 385 parameters, a zero last layer, standardised inputs with log₁₀ ε̇, and an ensemble of five combined by the geometric mean.  [4 marks · Likelihood: High]
Why it may be asked: every item is stated on report p. 9 and drawn in Figure 3 (p. 10); "show the parameter count" is a classic exam check.

**Key idea.** The model is Equation 1 multiplied by a learned correction factor exp(δ). δ comes from a small network: 5 inputs, two hidden layers of 16 tanh neurons, 1 output, 385 parameters. Its last layer starts at zero, so the untrained model is exactly Equation 1. Five copies trained from different random starts are combined by the geometric mean.

**Explanation.**

1. **The general concept.** A **multilayer perceptron (MLP)** passes its inputs through layers: each layer computes h = tanh(Wx + b), where W is a weight matrix and b a bias vector. An **ensemble** averages several separately trained networks to reduce the effect of the random start.
2. **The equations.**
   - σ̂_k = σ_JC(θ_k) · exp(δ_k), δ_k = w₃ᵀ tanh(W₂ tanh(W₁z + b₁) + b₂) + b₃.
   - Inputs x = (T, log₁₀ε̇, ρ, G, E11), standardised z = (x − μ)/s with training means μ and standard deviations s.
   - Ensemble: σ̂ = exp((1/5) Σ_k ln σ̂_k), the geometric mean.
3. **How it works, and why each choice.**
   - **exp(δ):** a relative correction (exp(δ) = 0.9 means 10 % below Equation 1); it always keeps the stress positive; in log space ln σ̂ = ln σ_JC + δ, so it is additive.
   - **Zero last layer:** w₃ = 0, b₃ = 0 → δ = 0 → exp(δ) = 1: training starts from Equation 1 and adds only what it misses.
   - **tanh:** smooth and bounded; its derivative 1 − tanh² is needed for the USERMAT slope (Q6).
   - **Standardisation:** ρ ≈ 2600 and E11 ≈ 0.05 differ by 10⁵ in size; without scaling, the large inputs would dominate.
   - **log₁₀ ε̇:** the rates 10⁻⁵, 10⁻⁴, 10⁻³ become −5, −4, −3, equally spaced. (Equation 1 uses the natural log of ε̇/10⁻⁵; do not mix them up.)
   - **Small network:** only 36 training curves; a big network would memorise them.
   - **Geometric mean:** the natural average in log space; it keeps the stress positive.
4. **In our project.** Five members, seeds 0–4 (report p. 9). The members score 0.390–0.478 MPa on their own; the ensemble scores 0.439 MPa, better than four of the five; they agree to a mean spread of 0.104 MPa (numbers.json: MemberBest, MemberWorst, TestMean, SpreadMean).

**Worked number: the 385 parameters.**
- Layer 1: 5 inputs × 16 weights + 16 biases = 80 + 16 = 96
- Layer 2: 16 × 16 + 16 = 256 + 16 = 272
- Output: 16 + 1 = 17
- **Total = 96 + 272 + 17 = 385** (numbers.json: Params)
- Per member with 7 Equation 1 constants: 392; five members: **1,960**.

Geometric mean example: two members at 100 and 144 MPa give √(100 × 144) = 120 MPa (arithmetic mean 122 MPa).

**Exam answer: write this.**
1. σ̂ = σ_JC(θ)·exp(δ): Equation 1 times a learned correction factor; exp keeps σ̂ > 0 and makes the correction relative.
2. δ from a 5–16–16–1 tanh MLP: inputs T, log₁₀ε̇, ρ, G, E11, standardised by training mean and s.d.; log₁₀ε̇ makes the three rate levels equally spaced.
3. Parameters: (5×16 + 16) + (16×16 + 16) + (16 + 1) = 96 + 272 + 17 = 385.
4. The last layer starts at zero, so δ = 0 and the untrained model is exactly Equation 1.
5. tanh is smooth, giving a continuous slope for the USERMAT.
6. Five members (seeds 0–4), each with its own 7 constants (1,960 numbers in total), combined by the geometric mean exp(mean ln σ̂_k). Members 0.390–0.478 MPa; ensemble 0.439 MPa; spread 0.104 MPa.

**Common mistakes / what the examiner looks for.**
- Getting 385 wrong (forgetting the biases).
- Saying the ensemble averages the weights. It averages log-stresses.

**Likely follow-up.**
- *Why 16 neurons?* Small data (36 curves); a wider 32–32 network was screened after the lock and did worse (CV 2.878 vs 2.098; report p. 20).
- *Why five members?* To reduce sensitivity to the random start at low cost; the spread (0.104 MPa) shows how much copies agree.

---

<a id="q31"></a>
### Q31. Explain your training recipe: Adam followed by L-BFGS, weight decay α = 1, and 4,096 Sobol collocation points.  [4 marks · Likelihood: Medium]
Why it may be asked: all are stated on report p. 9, and Figure 7 (p. 15) shows the two-stage loss curve.

**Key idea.** We trained with all 4,320 training points at once. Adam (1,500 steps) brings the model near a good minimum robustly; L-BFGS (up to 2,500 iterations) then polishes it precisely. Weight decay α = 1 keeps the network weights small, so exp(δ) does not blow up away from the data. The 4,096 Sobol points were where the physics penalty was evaluated; the selected model has λ = 0, so they were tested but not used in the final model.

**Explanation.**

1. **The general concept (Background).**
   - **Adam:** a gradient method that adapts the step for each parameter from running averages of the gradient and its square. Robust far from the optimum.
   - **L-BFGS:** a quasi-Newton method; it builds an approximate curvature (inverse Hessian) from recent gradients and takes near-Newton steps. Very fast near the optimum of a small, smooth, full-batch problem.
   - **Weight decay (L2 regularisation):** adds α·ΣW² to the loss, which prefers small weights and smooth functions.
   - **Sobol sequence:** a quasi-random sequence that fills a box more evenly than random points.
2. **The equation.** L = (1/N)Σ((σ̂ − σ)/s_y)² + λ(1/M)ΣR² + (α/N)ΣW², with N = 4,320, s_y = 27.376 MPa, M = 4,096, α = 1 on the weights only (`docs/spec.md` §6).
3. **How it works.**
   1. Adam, learning rate 0.005, 1,500 full-batch steps.
   2. L-BFGS, history 50, strong-Wolfe line search, up to 2,500 iterations.
   3. float64, fixed seeds, so the run is deterministic.
4. **In our project.**
   - α was fixed before the formal selection, by a check on the training folds only (decision M8). α = 0.001, 0.1, 1, 3 and 10 gave fold errors of 25.3, 4.8, 2.4, 4.2 and 4.6 MPa (`configs/jc_pinn.json`, development notes). α = 0.001 let exp(δ) blow up.
   - Member 0's loss fell from 0.171 to 0.0028 (complete-study-guide.md §19; report Figure 7). Every member used all 2,500 L-BFGS iterations (`docs/spec.md` §6).
   - Sobol points spanned 30–300 °C and the whole range of the other inputs (`configs/jc_pinn.json`).

**Worked number.** The loss fell by a factor of 0.171/0.0028 ≈ **61**. After training the weight term dominates the loss (0.00238–0.00243 against a data term of 0.00039–0.00041; `docs/spec.md` §6): the model is strongly regularised.

**Exam answer: write this.**
1. Full batch (4,320 points), loss = scaled MSE + λ·physics + α·weight decay.
2. Adam (lr 0.005, 1,500 steps): adaptive, robust start. Then L-BFGS (≤ 2,500 iterations, strong-Wolfe): quasi-Newton, fast precise finish. Loss of member 0: 0.171 → 0.0028.
3. Weight decay α = 1 keeps weights small and exp(δ) smooth; chosen on training folds only (α = 0.001 gave 25.3 MPa, α = 1 gave 2.4 MPa).
4. 4,096 scrambled Sobol points evenly covered the input box (30–300 °C) for the physics residual.
5. The selection chose λ = 0, so the collocation points were tested but carry no weight in the final model.

**Common mistakes / what the examiner looks for.**
- Saying the Sobol points are extra training data. They carry no stress values.
- Not knowing why two optimisers.

**Likely follow-up.**
- *Did L-BFGS converge?* It used its full 2,500 iterations; that does not prove a global optimum, but the fit, the reproducibility and the test error are good.
- *Is the run reproducible?* Yes on the same platform (FAST mode reproduced the weights exactly); a Windows Python 3.14 retrain gave 0.4350 against 0.4386 MPa (report p. 26).

---

<a id="q32"></a>
### Q32. Explain your data split and model selection: 36/37 by case, case-wise CV, whole-group hold-out, the balanced score and the lock. Why is the test "not blind"?  [4 marks · Likelihood: High]
Why it may be asked: the protocol is a central claim (report pp. 5–6, 12, 14) and the phrase "not a blind test" is in Chapter 7 (p. 26).

**Key idea.** We split the 73 simulations by case: 36 for training and 37 for testing. All model choices used the 36 training cases only, scored by a balanced average of interpolation (case-wise CV) and prediction at unseen conditions (whole temperature/rate groups hidden). The chosen model was locked with a fingerprint before the test cases were read, then scored once. It is "not blind" because the team had looked at the same 37 cases in earlier stages of the project.

**Explanation.**

1. **The general concept.**
   - **Data leakage:** when information from the test set influences training, the test score looks better than it should.
   - **Split by case:** all 120 points of one curve stay together; splitting by point would put near-identical neighbours in both sets.
   - **Cross-validation (CV):** split the training data into k folds; train on k − 1, test on the held-out one, and repeat.
   - **Group hold-out:** hide every case of one condition (here a temperature/rate pair) to test prediction at a condition never seen.
2. **The equations.** score = ½ (case-CV mean RMSE + mean of the 9 group-hold-out RMSEs) (decision M6).
3. **How it works.**
   1. Random 50/50 split by case, seed 42 → 36/37 (decision S2).
   2. 14 settings, each a 3-seed ensemble, on 3 case folds and 9 group hold-outs: 504 fits (37 minutes).
   3. The lowest score wins: λ = 0, joint constants, score 4.166 (CV 2.098, groups 6.235).
   4. Refit on all 36 cases as a 5-member ensemble; write the SHA-256 of `equation.json` to `selection_lock.json` **before** reading any test file.
   5. Read the 37 test cases and score once.
4. **In our project.**
   - Test: 0.439 MPa (numbers.json: TestMean).
   - Uneven split: 30 °C, 10⁻⁴ s⁻¹ has 8 test cases but only 1 training case; all eight largest test errors are there (report p. 15).
   - Not blind: earlier project stages explored these 37 cases, although they were excluded from all JC-PINN fitting and selection (report p. 26).
   - The group scores were part of the selection, so they are slightly optimistic (report p. 18).

**Worked number.** score = ½(2.098 + 6.235) = **4.166 MPa** (numbers.json: SelCV, SelGroups, SelScore). Training points: 36 × 120 = 4,320; test points 37 × 120 = 4,440 (numbers.json: TestPoints).

**Exam answer: write this.**
1. 73 simulations, split by case (whole curves) 36/37, seed 42, to avoid leakage between neighbouring points.
2. Model choice on training cases only: 3-fold case CV (interpolation) and 9 temperature/rate group hold-outs (unseen conditions).
3. Balanced score = ½(CV + groups); 14 settings, 504 fits; winner λ = 0, joint: ½(2.098 + 6.235) = 4.166 MPa.
4. The winner was refitted as a 5-member ensemble and locked (SHA-256 of `equation.json`) before any test file was read; then scored once: 0.439 MPa.
5. Not blind: the team had explored these 37 cases in earlier project stages, so we disclose it. The group errors are also slightly optimistic because they were used for selection.

**Common mistakes / what the examiner looks for.**
- Calling the test "blind" or "unseen data".
- Not explaining why groups are harder than random cases.

**Likely follow-up.**
- *Why not a blind test?* We had only 73 cases and the same split was used for every model; no fresh data existed.
- *What does the lock prove?* That the scored model is the one chosen before the test was read; any change to the file changes its hash.

---

<a id="q33"></a>
### Q33. Explain your metrics (RMSE, R², points within ±1 MPa, mean signed error). Is R² = 0.99952 enough to show the model is good?  [4 marks · Likelihood: Medium]
Why it may be asked: Table 1 (report p. 15) lists all these metrics, and an examiner often asks what a very high R² really means.

**Key idea.** RMSE measures the typical error in MPa; R² measures the share of the variation in stress that the model explains; "within ±1 MPa" counts how many points are close; the mean signed error shows bias. R² alone is not enough: our stresses vary over a wide range, so even a poor model can have a high R². Always quote the RMSE, the worst case, the bias and the error at unseen conditions together.

**Explanation.**

1. **The general concept and equations.**
   - **Per-curve RMSE:** RMSE_i = √[(1/120)Σ_j(σ̂_ij − σ_ij)²] (MPa). We report the **mean over the 37 curves**, plus the median and the worst.
   - **R²** = 1 − SSE/SST = 1 − Σ(σ̂ − σ)²/Σ(σ − σ̄)².
   - **Mean signed error (bias)** = mean(σ̂ − σ): positive means over-prediction on average.
   - **MAE** = mean|σ̂ − σ|.
2. **How it works.** R² compares the error with the spread of the data. If the data spread is large, R² is high even for a sizeable error.
3. **In our project (37 test cases, 4,440 points).**

| Metric | Value | Source |
|---|---:|---|
| Mean curve RMSE | 0.439 MPa | numbers.json: TestMean |
| Median / worst curve RMSE | 0.395 / 0.841 MPa (case 10) | numbers.json: TestMedian, TestWorst |
| MAE | 0.327 MPa | numbers.json: TestMAE |
| R² (all points) | 0.99952 | numbers.json: TestRsq |
| Points within ±1 MPa / ±0.5 MPa | 94.9 % / 80.2 % | numbers.json: TestWithinOne, TestWithinHalf |
| Mean signed error | +0.009 MPa; 17 cases high, 20 low | numbers.json: TestBias, CasesHigh, CasesLow |
| Largest single point error | 2.90 MPa | numbers.json: TestMaxAbs |
| Training fit | 0.356 MPa | numbers.json: TrainFit |

**Worked number (an estimate to show why R² is not enough).** The training stresses have a standard deviation of 27.376 MPa (`docs/spec.md` §6), so their variance is about 749 MPa². A model with an RMSE of 7.37 MPa (like Equation 1 alone) would have R² ≈ 1 − 7.37²/749 = 1 − 54/749 ≈ **0.93**, which still sounds good, but it is 17 times worse than ours.

**Exam answer: write this.**
1. RMSE per curve, then the mean over 37 curves: 0.439 MPa (median 0.395, worst 0.841, case 10).
2. R² = 1 − SSE/SST = 0.99952: the share of stress variation explained.
3. 94.9 % of points within ±1 MPa: a direct engineering measure.
4. Mean signed error +0.009 MPa, 17 high / 20 low: no systematic bias. Training fit 0.356 MPa, close to test: no over-fitting.
5. R² alone is not enough: with a stress spread of about 27 MPa, even a 7 MPa error gives R² ≈ 0.93. So we also quote RMSE, the worst case, the bias and the error on unseen groups (6.235 MPa).

**Common mistakes / what the examiner looks for.**
- Quoting only R².
- Confusing the mean of per-curve RMSEs (0.439) with the pooled RMSE over all points (0.504; complete-study-guide.md §23).

**Likely follow-up.**
- *Why report per-curve RMSE?* Each simulation is one independent case; per-curve errors show the spread across cases.
- *What is the error relative to the stress?* MAE 0.327 MPa is 0.38 % of the stress (numbers.json: TestMeanPct).

---

<a id="q34"></a>
### Q34. The plain MLP (0.143 MPa) and the control without Equation 1 (0.338 MPa) beat the JC-PINN (0.439 MPa) on the test set. Why did you choose the JC-PINN?  [4 marks · Likelihood: High]
Why it may be asked: our report says so openly (report p. 18, Figure 10; p. 25); an examiner will test whether we can defend the choice.

**Key idea.** Three reasons. (1) The project's aim was to test our Equation 1 as the governing law, so the model had to contain it. (2) The protocol chose among JC-PINN settings on training data only, before the test; the control was run only afterwards, and switching to it after seeing the test would break the lock. (3) On the random split the plain MLP wins, but at unseen temperature/rate conditions the JC-PINN has about half the MLP's error. The honest finding is that Equation 1 adds interpretability, not accuracy.

**Explanation.**

1. **The general concept.** A model is chosen *before* testing, by a stated rule, so that the test is a fair estimate of future error. Choosing after seeing test scores turns the test into part of training (selection bias).
2. **The numbers.**

| Model | Test (37) | Unseen groups | When it was run | Source |
|---|---:|---:|---|---|
| JC-PINN (selected, locked) | 0.439 | 6.235 | selected before the test | numbers.json: TestMean, SelGroups |
| Control: same network, Equation 1 off | 0.338 | 5.629 | post-hoc, after the lock (decision A1) | numbers.json: CtrlTest, CtrlGroups |
| Plain MLP, 2 Nov (baseline) | 0.143 | 11.90 | earlier stage | numbers.json: SingleTest, SingleGroups |

3. **How it works.**
   - A random split leaves similar conditions in training, so a pure interpolator (the MLP) does very well on it.
   - Hiding a whole condition is closer to real use, and there the JC-PINN is better than the MLP.
   - But the group scores were part of our selection, so "may favour the JC-PINN" (report p. 18).
   - The control shows the gain over the MLP comes from the training recipe (α = 1, log-space output), not from Equation 1 (`reports/jc_pinn_20261107/README.md`).
4. **In our project.** What Equation 1 still provides:
   - seven named constants with physical signs;
   - a model that starts from a stated law, with positive stress;
   - correct trends at all 2,579 checked points in 30–200 °C (report p. 19);
   - a 17-fold improvement over the law alone. The user decided to submit the locked model unchanged (decision A3).

**Worked number.** 11.90/6.235 = **1.9**: the MLP's unseen-group error is about twice the JC-PINN's. 0.439/0.143 = 3.1: on the random split the MLP is about three times more precise.

**Exam answer: write this.**
1. Aim: to test our customised JC law (Equation 1) as the governing equation, so it had to be in the model.
2. Protocol: choose on the 36 training cases only (balanced score), lock, then test once. The control was a post-hoc check; choosing it after seeing the test would break the protocol.
3. The MLP's 0.143 MPa is on a random split, which rewards interpolation; on hidden temperature/rate groups the JC-PINN has about half its error (6.235 vs 11.90 MPa). Caveat: those group scores were used in selection.
4. Honest finding: the control without Equation 1 is better everywhere (0.338 test, 5.629 groups). So the gain comes from the recipe; Equation 1 gives interpretability, positive stress, physical signs and a known starting point, not accuracy.
5. We report this openly rather than hide it.

**Common mistakes / what the examiner looks for.**
- Claiming the JC-PINN is "the best model". It is not the most accurate.
- Being defensive. He rewards a clear, honest trade-off.

**Likely follow-up.**
- *Would you choose differently now?* For accuracy alone, the control; but a new choice needs a new protocol and fresh test data, not the same 37 cases.
- *What is Equation 1 good for, then?* Interpretable constants, trends and a physical starting point; a governing law tested and found too rigid is itself a result.

---

<a id="q35"></a>
### Q35. "We held flow stress constant beyond ε = 0.0999. At 2 mm displacement, 102 bracket elements exceeded this strain." What does this mean for your results?  [4 marks · Likelihood: Medium]
Why it may be asked: the sentence is in Chapter 7 (report p. 26); an examiner will ask whether it spoils the bracket results.

**Key idea.** Our data stop at a strain of 0.0999, so the USERMAT holds the flow stress constant beyond it and flags the point. By 2 mm, 102 of 7,304 elements (1.4 %) had passed it. None had passed it at the peak, so the 100.5 kN peak is not affected. The forces after about 1.55 mm partly use this flat extension, which is an extrapolation; if the material kept softening, those forces would be lower.

**Explanation.**

1. **The general concept.** A data-driven law is only known inside its data. Beyond it, the code must choose something; a **constant (perfectly plastic) extension** is a simple, stable choice, but it is not evidence.
2. **The equation.** σ_y(ε̄_p) = σ_y(0.0999) and H = 0 for ε̄_p > 0.0999; range flag 1 is set (`umat/README.md`).
3. **How it works.** The flag is stored in state variable SVAR3 and kept for the whole history, so the affected elements can be counted and plotted.
4. **In our project.**
   - 5 mm mesh: 102 of 7,304 elements flagged at 2 mm (numbers.json: BrUsermatFlagged); 2.5 mm mesh: 648 of 58,432 (numbers.json: MeshFlagFine).
   - When the flags appear (saved histories `bracket/ansys_usermat/mesh_uy_2026-11-18/usermat_5mm_history.csv` and `usermat_2p5mm_history.csv`, column `n_elem_flag`):
     - 5 mm mesh: first at UY = 1.55 mm (14 elements), after the peak at 1.150 mm;
     - 2.5 mm mesh: first at UY = 1.044 mm (112 elements), after its peak at 0.845 mm.
   - So the peaks are inside the data range; only the post-peak branch uses the extension.
   - At 2 mm the largest element EQPS is 0.12 (5 mm) and 0.32 (2.5 mm) (numbers.json: MeshEqpsCoarse, MeshEqpsFine).

**Worked number.** 102/7,304 = **1.4 %** of the elements at 2 mm; 648/58,432 = 1.1 % on the finer mesh.

**Exam answer: write this.**
1. The data end at ε = 0.0999, so beyond it the USERMAT holds σ_y constant (H = 0, perfectly plastic) and sets flag 1.
2. At 2 mm, 102 of 7,304 elements (1.4 %) were flagged; on the 2.5 mm mesh, 648 of 58,432.
3. No element was flagged up to the peak on either mesh (first flags at UY = 1.55 mm and 1.044 mm), so the peak values are inside the data range.
4. The post-peak forces partly use the flat extension: an extrapolation. If the material kept softening, they would be lower; if it hardened or fractured, different.
5. These forces are also mesh dependent, so we use them only to compare cases on the same mesh.

**Common mistakes / what the examiner looks for.**
- Saying the flat extension is "physical".
- Not knowing whether the peak is affected (it is not).

**Likely follow-up.**
- *Why not extrapolate the network beyond 0.0999?* An unconstrained network beyond its data can give anything, including negative slopes that grow; holding it flat is predictable and is flagged.
- *Why do flagged elements grow on the finer mesh?* Localisation: the finer mesh concentrates more strain into its smaller elements (Q12).

---

# 7. Ranking the inputs

Four teams got the same words: "Rank the following features, along with proper reasoning, according to its sensitivity on plastic deformation."

<a id="q36"></a>
### Q36. Rank strain, strain rate, temperature, density (porosity) and G by their effect on the plastic flow stress, with reasons.  [4 marks · Likelihood: High]
Why it may be asked: asked of Teams 4, 7, 9 and 11; our Figure 12 (report p. 19) already ranks porosity, G and temperature.

**Key idea.** Over the data ranges, the order is: **strain > temperature > strain rate > G > density (porosity)**. Strain and temperature change the flow stress by tens of percent, strain rate by up to 25 % (with a sign that flips along the curve), G by about 4–5 %, and density by only about 0.2–0.3 %.

**Explanation.**

1. **The general concept.** **Sensitivity analysis** asks how much an output changes when one input changes. The simplest form is **one-at-a-time**: move one input across its range and keep the others fixed. Because inputs have different units, compare the *output change over each input's realistic range*, or use a normalised sensitivity S = (∂σ/∂x)(x/σ).
2. **The equation.** Percentage change = 100 × (σ_high/σ_low − 1), with the other inputs at the study point.
3. **How it works.** We used two sources: the data (Figure 12: pairs of cases that differ in one input) and the locked model at the study point (sensitivity_study_point.json, prediction only).
4. **In our project.**

| Rank | Input (data range) | Change in flow stress | Physical reason (Background where general) | Source |
|---|---|---|---|---|
| 1 | Strain, 0.0002 → 0.0999 | −44.6 % along the study-point curve (136.06 → 75.41 MPa) | Every supplied curve softens; cause unknown (Q27) | sensitivity_study_point.json |
| 2 | Temperature, 30 → 200 °C | curve mean −31.3 % (−13.7 % at the start, −72.8 % at the end); data: 30 → 100 °C gives −10.01 % | Thermal activation helps dislocations pass obstacles; recovery; the [1 − T*ᵐ] term | sensitivity_study_point.json; report p. 19, Figure 12 |
| 3 | Strain rate, 10⁻⁵ → 10⁻³ s⁻¹ | +25.4 % at the start, −15.9 % at the end (curve mean +9.2 %) | Less time for thermal activation → higher stress; but faster cases soften faster, so the curves cross | sensitivity_study_point.json |
| 4 | G, 23,313.95 → 25,300 MPa | curve mean +4.4 %; data: 5.45 % | Strength scales with the lattice's shear stiffness (Taylor: σ ∝ G) | sensitivity_study_point.json; numbers.json: PorG |
| 5 | Density, 2488.05 → 2700 kg/m³ (φ 7.85 → 0 %) | curve mean +0.23 %; data: 0.34 % | Small in these simulations (Q37) | sensitivity_study_point.json; numbers.json: PorData |

   - In the data, one level step moves the curve by about 22 MPa (temperature), 17 MPa (rate), 3 MPa (G) and 0.2 MPa (density) (complete-study-guide.md §7, from the EDA slide).
   - On the bracket, per percent change of input, G acts about **19 times** more strongly than density on the peak (numbers.json: PorBrGOverDens; report p. 21). Strain rate and temperature were not varied in the bracket runs (all at 100 °C, 10⁻⁴ s⁻¹).

**Worked number.** G over density in the data: 5.45/0.34 ≈ **16** (numbers.json: PorRatio).

**Exam answer: write this.**
Ranking (largest effect first), over each input's data range at the study point:
1. **Strain:** −44.6 % (136 → 75 MPa from ε = 0.0002 to 0.0999); the simulated material softens.
2. **Temperature:** 30 → 200 °C lowers the curve mean by 31 % (data: 30 → 100 °C, −10 %); heat helps dislocations overcome obstacles (thermal softening).
3. **Strain rate:** 10⁻⁵ → 10⁻³ s⁻¹ raises the start by 25 % but lowers the end by 16 %; faster loading leaves less time for thermal activation, but faster cases soften faster, so the curves cross.
4. **G:** about 4–5 % (data 5.45 %); strength scales with the lattice shear stiffness (Taylor: σ ∝ G).
5. **Density (porosity):** only 0.2–0.3 % (data 0.34 %), 16 times weaker than G.
Caveat: one-at-a-time ranking at one study point; in a real part G falls with porosity, so porosity's real effect comes mostly through G.

**Common mistakes / what the examiner looks for.**
- Ranking without numbers or reasons.
- Forgetting that the rate effect changes sign along the curve.
- Saying "porosity has the largest effect" because the project is about porosity.

**Likely follow-up.**
- *Is ranking at one point enough?* No; the order of temperature and rate can change with condition (for example, the rate effect is larger at 30 °C). A global method (Sobol indices) would average over the whole input space.
- *Why is G so much stronger than density?* In these simulations density was varied separately from G; the stiffness effect lives in G (Q37).

---

<a id="q37"></a>
### Q37. Porosity from 0 to 7.85 % lowered the simulated stress by only 0.34 %. Is that counter-intuitive? Explain Figure 12 and defend the result honestly.  [9 marks · Likelihood: High]
Why it may be asked: last year Team 2's 9-point question was about a trend that looked counter-intuitive; our whole project is about porosity, yet the density effect is tiny (report p. 19, Figure 12; p. 25).

**Key idea.** Yes, it looks counter-intuitive. A simple "less metal carries the load" estimate would give about 7.85 % at φ = 7.85 %, which is 23 times more than the 0.34 % in the data. But the effect is real (all 72 pairs agree), grows with temperature, and the JC-PINN reproduces it. The reason it is small is that in these simulations density was varied **separately** from the shear modulus G, and G carries most of the effect. When we let G fall with porosity, the bracket effect grew from −0.17 % to −3.38 %, and even that is a lower estimate.

**Explanation.**

1. **The general concept (Background).**
   - Pores remove load-bearing material. The simplest estimate: σ_porous ≈ σ_dense(1 − φ).
   - They also **concentrate stress** around themselves, start cracks, and lower the stiffness (Q45).
   - Background (not verified for our material): porosity usually affects ductility, fatigue and toughness far more than yield strength, because those depend on the largest defect.
2. **The equations.** Area estimate: 1 − φ = 0.9215 at φ = 7.85 %, so −7.85 %. Our fitted law: (1 − φ)^r with r = 0 (Equation 1 alone) and r ≈ 0.041 implied by the data, giving −0.34 % (Q22).
3. **How it works: reading Figure 12.**
   - **Left:** for every pair of simulations that differ *only* in density, the % stress drop against φ. Circles: simulation; crosses: JC-PINN; lines by temperature. All drops are positive and small, rising with φ and with temperature.
   - **Right:** mean stress drop when one input changes at a time: porosity 0 → 7.85 %: **0.34 %**; G 25,300 → 23,314 MPa: **5.45 %**; temperature 30 → 100 °C: **10.01 %**.
4. **In our project.**

| Quantity | Value | Source |
|---|---:|---|
| Pairs with lower density → lower stress | 72 of 72 | numbers.json: PorPairs; report p. 19 |
| Mean drop, φ 0 → 7.85 % | 0.34 % (0.30 MPa) | numbers.json: PorData, PorMPa |
| By temperature (data) | 0.25 / 0.30 / 0.53 % at 30 / 100 / 200 °C | report p. 19, Table 3 |
| By temperature (JC-PINN) | 0.18 / 0.26 / 0.60 % | report p. 20, Table 3 |
| JC-PINN mean; correlation with data | 0.31 %; 0.97 (24 full-range pairs), 0.95 (all 72) | numbers.json: PorModel, PorFullCorr, PorCorr |
| G effect over its range; ratio to porosity | 5.45 %; 16 times | numbers.json: PorG, PorRatio |
| Bracket peak, density only (G fixed) | −0.17 % | numbers.json: PorDensPeakChangePct |
| Bracket peak, G coupled (D5) | −3.38 % (stiffness −7.85 %, force at 2 mm −5.12 %) | numbers.json: GphiPeakChangePct |
| Bracket peak, mesh halved | −9.8 % | numbers.json: BrMeshPeakChangePct |

**Worked number.** Area estimate ÷ data: 7.85 %/0.34 % ≈ **23**. And G vs density in the data: 5.45/0.34 ≈ **16**.

**Exam answer: write this.** (about 450 words)

*What Figure 12 shows.* The left plot takes every pair of simulations that differ only in density (same T, rate and G) and plots the stress drop against porosity φ = 1 − ρ/2700. All 72 pairs drop, so the effect is real and consistent. It is small: 0.34 % (0.30 MPa) from φ = 0 to 7.85 %. It grows with temperature: 0.25 % at 30 °C, 0.30 % at 100 °C, 0.53 % at 200 °C. Our JC-PINN predicts 0.31 %, with the right sign in all 72 pairs and a correlation of 0.97. The right plot compares one-at-a-time effects: porosity 0.34 %, G 5.45 %, temperature (30 → 100 °C) 10.01 %.

*Why it is counter-intuitive.* Pores remove load-bearing metal. The simplest estimate, σ ∝ (1 − φ), predicts 7.85 % at φ = 7.85 %, about 23 times more. Pores also concentrate stress and start cracks, which would make the real effect larger still.

*Why it is small here.* (1) In the supplied design, density and G were varied independently. Density alone is only part of porosity: the stiffness part lives in G, which changes stress 16 times more. (2) The simulations are homogenised: they do not resolve pores, stress concentrations or damage. (3) We do not know how the generator used density (open question Q2). So "0.34 %" is the effect of the density variable in these simulations, not the effect of real pores.

*What happens when we couple them.* In a real part, G falls with porosity. With the assumed Voigt rule G = 25300(1 − φ), the bracket peak drops 3.38 % (stiffness 7.85 %, force at 2 mm 5.12 %), against 0.17 % for density alone. Because Voigt is the stiffest possible G(φ), this is a lower estimate.

*Our honest defence.* We report the number as the data give it. We do not claim pores are harmless: Equation 1's r = 0 only means the separable fit could not resolve the effect. We state that the bracket porosity effect depends mainly on G(φ), which is assumed, and that the mesh effect (−9.8 %) is larger than either porosity effect. Fracture and fatigue, where pores matter most, are outside the data.

*Sketch (describe in words):* left, straight lines from the origin rising with φ, steeper for 200 °C, all below 0.8 %; right, three bars of 0.34, 5.45 and 10.01 %.

*What we would do next.* Measure G(φ) and K_IC(φ) on printed coupons; RVEs with explicit pores (Q11).

*Conclusion.* The small effect is real for these simulations but does not describe real pores fully; our bracket results show that porosity acts mainly through stiffness, and that the true effect is probably larger than our estimate.

**Common mistakes / what the examiner looks for.**
- Saying "porosity does not matter". He will challenge it immediately.
- Not separating the density variable from real porosity.
- Missing the temperature trend in Figure 12.

**Likely follow-up.**
- *Why does the drop grow with temperature?* The data show it (0.25 → 0.53 %); a plausible reason is that the matrix weakens with heat, so losing material matters more. We cannot confirm the generator's mechanism.
- *Which porosity effect would you quote for design?* The coupled one (−3.38 % peak), as a lower estimate, with the mesh caveat.

---

# 8. A fitted equation against a stated property

Teams 5 and 12 were asked: "The chosen yield strength is 300 MPa. Is it compatible with your equation? If not, what is the effect on the FEM?"

<a id="q38"></a>
### Q38. The Workbench EP material yields at 251 MPa with E = 76,600 MPa, but the JC-PINN starts at 136 MPa with E = 65,279 MPa. Are these compatible? What is the effect on the FEM results?  [4 marks · Likelihood: Medium]
Why it may be asked: the same style as Teams 5 and 12; our report compares the EP and JC-PINN brackets (report p. 20, Figure 14) and quotes the stiffness ratio 0.852.

**Key idea.** No, they are not the same material condition. The EP card yields at 1.85 times our initial flow stress and has a 17 % higher modulus. So the EP bracket is stiffer, yields later and keeps hardening, while ours yields early and softens. The comparison in Figure 14 shows that the decks behave alike apart from the material; it is not a validation of either.

**Explanation.**

1. **The general concept.** Before comparing FE results, check that the material inputs agree: the elastic modulus, the yield stress and the shape of the hardening curve. If they differ, the results differ for that reason alone.
2. **The equations.** Initial stiffness ∝ E. First-yield load P_y = σ_y/k, where k is the elastic stress per kN at the hot spot (k does not depend on E for a given load and ν).
3. **How it works.**
   - Put the same condition into both laws and compare the numbers.
   - Predict the effect on the structure: stiffness ratio, first-yield load, post-yield trend.
4. **In our project.**

| | Workbench EP card | JC-PINN USERMAT (study point) | Source |
|---|---:|---:|---|
| Temperature | 25 °C (card) | 100 °C | complete-study-guide.md §39 |
| E | 76,600 MPa | 65,279 MPa (2G(1 + ν)) | complete-study-guide.md §39 |
| Initial yield | 251.45 MPa | 136.06 MPa | complete-study-guide.md §39; numbers.json: ClStudyFlowStress |
| After yield | hardening to 524.3 MPa at ε_p = 0.07 | softening to 75.41 MPa at 0.0999 | complete-study-guide.md §39; numbers.json: SeSFinal |
| Source | not recorded | supplied simulations | complete-study-guide.md §39 |

   - Even at 30 °C our model starts at only 131–159 MPa (complete-study-guide.md §27.3), so the gap is not just temperature.
   - **Effect on FEM:** stiffness 140.8 against 120.0 kN/mm (ratio 0.852 = 65,279/76,600); EP force still rising at 2 mm (220.5 kN), ours peaks at 100.5 kN (numbers.json).
   - **Effect on the CL load:** the limit load came from our 136.06 MPa: 136.06/3.788 = 35.9 kN. With the EP yield it would be 251.45/3.788 ≈ 66.4 kN (illustration only). So the yield value directly sets the assessment load.

**Worked number.** 251.45/136.06 = **1.85**; 76,600/65,279 = 1.17; 251.45/3.788 = **66.4 kN** against 35.9 kN.

**Exam answer: write this.**
1. Not compatible: the EP card (Workbench "AlSi10Mg – EP") has E = 76,600 MPa and yields at 251 MPa, then hardens; our JC-PINN at the study point has E = 65,279 MPa and starts at 136 MPa, then softens. 251/136 = 1.85.
2. They are different material conditions; the EP card has no recorded source, and our data's units are user-confirmed without generator documentation.
3. Effect on the bracket: stiffness 140.8 vs 120.0 kN/mm (ratio 0.852 = ratio of E); the EP bracket yields later and still hardens at 2 mm (220.5 kN); ours peaks at 100.5 kN and softens.
4. Effect on CL: our limit load is 136.06/3.788 = 35.9 kN; with 251 MPa it would be about 66 kN.
5. So Figure 14 is a comparison of materials, not a validation. Which is closer to the real printed bracket needs coupon tests.

**Common mistakes / what the examiner looks for.**
- Treating the EP run as "the real material" or as a check of ours.
- Missing the consequence for the 35.9 kN load.

**Likely follow-up.**
- *Why use the EP card at all?* As a hardening reference on the same mesh and loads, and as a mesh-study control (Q12).
- *Could you have used E = 76,600 in the USERMAT?* Yes, through constant 7 (optional elastic G), but G is also a model input, and the data's G levels define our E.

---

<a id="q39"></a>
### Q39. Is A = 148.77 MPa the yield strength of the material? What initial yield did ANSYS actually use, and does the bracket agree with it?  [4 marks · Likelihood: Medium]
Why it may be asked: the C4 style ("is the stated value compatible with the equation?") applied to our report's constants (p. 14) and the bracket stress (p. 20).

**Key idea.** No. A is a fitted constant: Equation 1's stress at zero strain at the *reference* condition (30 °C, 10⁻⁵ s⁻¹, G = G₀, no pores). ANSYS used the JC-PINN's flow stress at the first data strain at the run's own condition: 136.06 MPa at the study point. The bracket agrees: its largest element stress is 136.0 MPa.

**Explanation.**

1. **The general concept.** In the classic JC law, A is the yield stress at the reference rate and temperature. But it is only a yield stress if the strain is plastic strain and the curve starts at yield. Our curves have no elastic part, so "yield" means the first data point.
2. **The equation.** At ε → 0 and the reference condition, every factor except [A − Bεⁿ] equals 1, so σ_JC → A. At other conditions: σ_JC(0.0002) = 148.31 × [rate][temperature][G][porosity] factors.
3. **How it works.** The USERMAT holds σ_y at its value at ε̄_p = 0.0002 for any smaller plastic strain, so that value is the initial yield stress (`umat/README.md`).
4. **In our project.**
   - Equation 1 alone at the study point and ε = 0.0002: 148.31 × 1.0673 × 0.9032 × 0.9784 = **139.9 MPa** (recomputed from `equation_only.json`).
   - The JC-PINN at the same point: **136.06 MPa** (numbers.json: ClStudyFlowStress). This is what ANSYS used.
   - Inside the JC-PINN, A is 87.72 MPa (not identifiable on its own; Q26).
   - Bracket check: the largest element von Mises stress is 136.0 MPa (numbers.json: BrUsermatPeakStress; report p. 20); the single-element test peaks at 135.82 MPa (complete-study-guide.md §35.2).
   - First yield of the bracket: 136.06/3.788 = 35.9 kN at the R10 fillet (numbers.json: ClFirstYieldkN).

**Worked number.** Equation 1 at 30 °C, 10⁻⁵ s⁻¹, ρ = 2700, G = 25300, ε = 0.0002: 148.77 − 526.23 × 0.0002^0.828 = **148.31 MPa**, close to A because 0.0002 is almost zero strain (complete-study-guide.md P2).

**Exam answer: write this.**
1. A = 148.77 MPa is a fitted constant: Equation 1's stress as ε → 0 at the reference condition (30 °C, 10⁻⁵ s⁻¹, G₀, φ = 0). It is not a measured yield strength.
2. Our data have no elastic segment, so "yield" is the first data point (ε = 0.0002).
3. At the bracket's study point (100 °C, 10⁻⁴ s⁻¹, φ = 4 %, G = 24541), Equation 1 alone gives 139.9 MPa and the JC-PINN 136.06 MPa; ANSYS used the JC-PINN value as the initial yield.
4. The bracket agrees: largest element stress 136.0 MPa (report p. 20); first yield at the R10 fillet at 35.9 kN.
5. Inside the JC-PINN, A is 87.72 MPa because the backbone and correction trade off; only the whole model is meaningful.

**Common mistakes / what the examiner looks for.**
- Calling A "the yield strength of AlSi10Mg".
- Not checking it against the bracket output.

**Likely follow-up.**
- *Why is the JC-PINN value (136.06) below Equation 1's (139.9)?* The correction exp(δ) adjusts the level to the data at that condition.
- *Is 136 MPa realistic for printed AlSi10Mg?* We cannot say without tests; it is the value of the supplied simulations.

---

# 9. Critical flaw length

Our report's last result. It is technical and full of quotable numbers, so a 9-point question on it is likely.

<a id="q40"></a>
### Q40. Explain how you assessed the critical flaw length: the 35.9 kN load, the 1.15 factor, the BS 7910 Option 1 FAD, the interaction integral and K_mat = 36–50 MPa√m. Why is "CL > 30 mm" a bound and not a value?  [9 marks · Likelihood: High]
Why it may be asked: the critical flaw length is in our research question (report p. 3), with a full method on pp. 23–24 (Figure 21). "We can give only a lower bound" (p. 24) is the kind of statement he challenges.

**Key idea.** We modelled a through-thickness crack at the R10 fillet in a 2D plane-strain section, from 1 to 30 mm long. For each length we found the crack driving force K_I (interaction integral) and the collapse load (JC-PINN USERMAT runs). We combined them in the BS 7910 failure assessment diagram (FAD). At the bracket's own limit load, 35.9 kN, every crack up to 30 mm passed, at every porosity and toughness. So the critical length is **longer than 30 mm**; we do not know how much longer, because we did not model longer cracks.

**Explanation.**

1. **The general concept.**
   - **Critical flaw length (CL):** the longest crack that a part can carry under a given load without failing.
   - **Linear elastic fracture mechanics (LEFM):** a crack fails when the stress intensity factor K_I = Yσ√(πa) reaches the fracture toughness K_IC. It is valid only if the plastic zone at the tip is small.
   - **Failure assessment diagram (FAD, BS 7910):** checks fracture and plastic collapse together, so it stays valid when the section yields.
   - **Damage tolerance (14 CFR 25.571(b), Background):** a cracked structure must still carry the **limit load** (the largest load expected in service), with no extra 1.5 factor.
2. **The equations.**
   - Limit load: P_L = min(σ_y/k_vm, P_peak/(1.5 × 1.15)).
   - K_r = k(a)·P/K_mat (fracture ratio); L_r = P/P_C(a, φ) (collapse ratio).
   - Option 1 curve: f(L_r) = (1 + ½L_r²)^(−½)[0.3 + 0.7 exp(−μL_r⁶)], μ = min(0.001E/σ_y, 0.6); cut off at L_r = 1 (a softening material carries nothing above its peak).
   - Safe if K_r < f(L_r). Residual strength P_f: the load at which the point reaches the curve.
   - Symbols: k(a) = K_I/P (MPa√m per kN); P_C = collapse (peak) load of the cracked section (kN); K_mat = toughness (MPa√m); E, σ_y in MPa.
3. **How it works.**
   1. **Load.** First yield at the R10 fillet: σ_y/k_vm = 136.06/3.788 = 35.92 kN; the other bound, 100.5/1.725 = 58.3 kN, is higher; so P_L = **35.9 kN** (decision F2). The fitting factor 1.15 gives a sensitivity load of **41.3 kN**.
   2. **Crack model.** PLANE183, plane strain (the bracket is a 40 mm extrusion), edge crack from the fillet's highest-tension point, perpendicular to that tension, a = 1–30 mm (10 lengths). Quarter-point (singular) elements at the tip; K_I from the **interaction integral** (6 contours, agreeing within 0.3 %).
   3. **Collapse load.** JC-PINN USERMAT runs at φ = 0, 4, 7.85 % with G coupled (D5): P_C = peak reaction.
   4. **Toughness.** K_mat = 36, 40, 50 MPa√m from the literature (Hitzler et al.: 40–60; AlRedha et al.: 35.9, 40.5, 49.8), the same at every porosity, because no K_IC(φ) is known (decision F1; report p. 24).
   5. **Assessment** for every a, φ and K_mat.
4. **In our project.**
   - Weakest case: a = 30 mm, φ = 7.85 %, K_mat = 36 → P_f = **44.80 kN**, reserve factor 1.248 (44.36 kN and 1.236 with the second collapse peak) (numbers.json: ClWeakPfkN, ClMinRF; report p. 23).
   - Porosity lowers the limit load by 2.3 % (36.25 → 35.43 kN) and the 30 mm residual strength by about 2.0 % (report p. 23).
   - Checks: the 2D section collapses 12.4 % below 3D (conservative) but has 5.0 % less fillet tension per kN (not conservative); raising every K_I by 5.2 % still leaves 43.3 kN > 41.3 kN (numbers.json: ClTwoDPeakPct, ClTwoDSOnePct, ClKScaledWeakkN).
   - If K_IC were 20 MPa√m (Paul et al., outside the band), CL would be 23.4–23.5 mm (report p. 24).
   - **Why a bound:** the longest modelled crack is 30 mm and it survives, so CL > 30 mm; the crack line leaves the section at about 39 mm, so longer cracks were not modelled (report p. 24).

**Worked number: the weakest case at the limit load** (numbers.json: ClWeakk, ClWeakPC, ClWeakMu …).
- K_I = k·P = 0.5774 × 35.9 = **20.73 MPa√m**; K_r = 20.73/36 = **0.576**.
- L_r = 35.9/49.96 = **0.719**.
- μ = min(0.001 × 62,015/134.20, 0.6) = 0.462.
- f(0.719) = (1 + 0.5 × 0.719²)^(−½) × [0.3 + 0.7 e^(−0.462 × 0.719⁶)] = **0.853**.
- 0.576 < 0.853 → inside the FAD: **safe**. Failure only at P_f = 44.80 kN (K_r = f = 0.718, L_r = 0.897); 44.80/35.9 = 1.248.

**Exam answer: write this.** (about 480 words)

*Aim.* Find the longest crack at the bracket's most stressed corner, the R10 fillet, that can still carry the design load, and how porosity changes it.

*Load.* We have no service load, so we used the bracket's own capability. Elastically the fillet's von Mises stress rises by 3.788 MPa per kN of pin load; our flow stress at first yield is 136.06 MPa, so first yield is at 136.06/3.788 = 35.9 kN. The other bound, peak/(1.5 × 1.15) = 100.5/1.725 = 58.3 kN, is higher, so the limit load is 35.9 kN. Under damage-tolerance rules (14 CFR 25.571(b)), a cracked part must carry limit load with no extra 1.5 factor. 41.3 kN (× 1.15 fitting factor) is a sensitivity check.

*Crack driving force.* The bracket is a 40 mm extrusion, so we used a 2D plane-strain section (PLANE183) with a through-thickness edge crack starting at the fillet's highest-tension point, perpendicular to that tension, from 1 to 30 mm. Quarter-point elements at the tip reproduce the 1/√r singularity. The interaction integral (6 contours, within 0.3 %) gives K_I, and k(a) = K_I/P; for a = 30 mm, k = 0.577 MPa√m per kN.

*Collapse load.* JC-PINN USERMAT runs of the cracked section at φ = 0, 4 and 7.85 % (G coupled) give the peak reaction P_C(a, φ).

*Assessment.* BS 7910 Option 1 FAD: K_r = kP/K_mat, L_r = P/P_C, failure when K_r = f(L_r) = (1 + ½L_r²)^(−½)[0.3 + 0.7e^(−μL_r⁶)], with L_r ≤ 1 because our material softens. K_mat = 36, 40, 50 MPa√m from published LPBF AlSi10Mg tests, the same at every porosity (no K_IC(φ) is known).

*Result.* At 35.9 kN every crack up to 30 mm passes, at every porosity and toughness. Weakest case (30 mm, φ = 7.85 %, K_mat = 36): K_r = 0.576 < f = 0.853; it fails only at 44.80 kN, a reserve factor of 1.248, also above 41.3 kN. The bracket is limited by yield, not fracture. Porosity lowers the limit load by 2.3 % and the residual strength by about 2 %.

*Why a bound.* We modelled cracks only up to 30 mm (the crack line leaves the section at about 39 mm), and all survived. So we know CL > 30 mm, not its value.

*Sketch (describe in words):* the FAD is a curve that starts at K_r = 1 on the left, falls as L_r rises, and is cut off at L_r = 1. Mark our point (0.72, 0.58) inside it. Draw a line from the origin through the point; where it meets the curve is failure.

*Limits.* 35.9 kN is a capability bound, not a service load, and first yield is not mesh converged (28.5 kN on the finer mesh, which only lengthens CL). The 2D section has 5 % less fillet tension than 3D (raising K_I by 5.2 % still gives 43.3 kN). A K_IC of 20 MPa√m would give CL ≈ 23.5 mm. Nothing is experimentally validated.

*Conclusion.* CL > 30 mm at the limit load for every porosity studied: a bound under stated assumptions, not a measured value.

**Common mistakes / what the examiner looks for.**
- Writing "CL = 30 mm".
- Calling 35.9 kN a service load.
- Using von Mises stress to drive a crack (the crack-opening stress is the maximum principal stress).
- Forgetting why the FAD, not plain LEFM (Q41).

**Likely follow-up.**
- *Why cut the FAD at L_r = 1?* L_r = 1 is the collapse load; a softening material cannot carry more.
- *What would turn the bound into a value?* A service load from a wing-loads analysis, a measured K_IC(φ), longer cracks in a 3D model, and a mesh-converged limit load.

---

<a id="q41"></a>
### Q41. Why did you not use the simple formula a_c = (1/π)(K_IC/Yσ)²?  [4 marks · Likelihood: Medium]
Why it may be asked: it is the textbook formula an examiner expects; our report uses a more complex method (report pp. 23–24).

**Key idea.** The simple formula is linear elastic fracture mechanics (LEFM). It needs a known remote stress σ, a known geometry factor Y, and a plastic zone that is small compared with the crack. None of these held: there was no service stress, no handbook Y for our fillet, and at our yield stress the plastic zone is many millimetres, as large as the cracks. So we computed K_I by FE and used a failure assessment diagram, which allows for yielding.

**Explanation.**

1. **The general concept (Background).** LEFM: K_I = Yσ√(πa); fracture when K_I = K_IC, so a_c = (1/π)(K_IC/Yσ)² when Y does not depend on a. Validity: **small-scale yielding**, a plastic zone much smaller than the crack and the ligament.
2. **The equations.** Irwin plastic-zone size (plane stress): r_p = (1/2π)(K_I/σ_y)²; in plane strain about a third of that.
3. **How it works.** If r_p is comparable with a or with the remaining section, LEFM overestimates the safe crack length; an elastic–plastic method (J-integral, CTOD or a FAD) is needed.
4. **In our project.**
   - No service load exists, so there is no σ to insert (report p. 8).
   - Y for a crack at an R10 fillet in a bent bracket is not in a handbook; we computed K_I directly by the interaction integral.
   - At σ_y ≈ 136 MPa, r_p is 3–31 mm for K = 20–60 MPa√m (numbers.json: ClPlasticZoneMin, ClPlasticZoneMax): as large as the cracks (1–30 mm) and the 40 mm plate.
   - Von Mises stress (what the bracket contour shows) does not open a crack; the maximum principal stress does (Q17).
   - So we used BS 7910 Option 1, which combines fracture (K_r) with collapse (L_r) (Q40).

**Worked number (illustration).** With K_IC = 40 MPa√m, Y = 1.12 and σ = 136 MPa: a_c = (1/π)(40/(1.12 × 136))² m = **22.0 mm**, but r_p = (1/2π)(40/136)² m = **13.8 mm**: the plastic zone is more than half the crack length, so LEFM is not valid (complete-study-guide.md P14).

**Exam answer: write this.**
1. a_c = (1/π)(K_IC/Yσ)² is LEFM; it needs a known stress σ, a known Y and small-scale yielding.
2. We had no service load (no σ) and no handbook Y for a fillet crack, so we computed K_I = k(a)P with the interaction integral.
3. At σ_y ≈ 136 MPa the Irwin plastic zone r_p = (1/2π)(K/σ_y)² is 3–31 mm for K = 20–60 MPa√m, as large as the cracks: LEFM is invalid.
4. Example: K_IC = 40, Y = 1.12, σ = 136 MPa → a_c = 22 mm but r_p = 13.8 mm.
5. So we used the BS 7910 FAD, which also checks plastic collapse (L_r) and stays valid with yielding.

**Common mistakes / what the examiner looks for.**
- Using the peak von Mises stress as σ.
- Not checking small-scale yielding.

**Likely follow-up.**
- *When would LEFM be fine?* For a brittle material, or a high-strength material at stresses well below yield, where r_p ≪ a.
- *What does a J-integral approach add?* It measures the crack driving force in elastic–plastic material directly; the interaction integral we used is its elastic, mode-separating version.

---

# 10. Alternative ML models

Teams 9 and 12 were asked: "Suggest an alternative ML model or approach to develop a microstructure-sensitive constitutive law."

<a id="q42"></a>
### Q42. Suggest an alternative ML model or approach for this microstructure-sensitive constitutive law. Give its pros and cons for our data.  [4 marks · Likelihood: Medium]
Why it may be asked: asked of Teams 9 and 12 word for word; our report compares only an MLP and the JC-PINN (report p. 18).

**Key idea.** Our data are small (36 training curves, 5 inputs) and smooth, and the law must run inside ANSYS with a slope. For this, the best alternative is a **Gaussian process with Equation 1 as its mean**. It suits small data, gives an uncertainty with every prediction and has smooth derivatives. Other options are a monotonic (sign-constrained) network, symbolic regression, or a recurrent network if unloading matters. Tree methods are poor here because they give no usable slope.

**Explanation.**

1. **The general concept.** A good ML constitutive law must: fit the data; behave physically (signs, positivity); give a smooth slope for the tangent (Q1); be fast at every integration point; and, ideally, say how uncertain it is.
2. **The equations (Background).**
   - Gaussian process (GP): σ(x) ~ GP(m(x), k(x, x′)), with mean m(x) = σ_JC(x) and a kernel such as k = s² exp(−|x − x′|²/2ℓ²). The prediction comes with a variance.
   - Monotonic network: constrain weights so that ∂σ/∂T ≤ 0, ∂σ/∂G ≥ 0, ∂σ/∂ρ ≥ 0 by construction.
3. **How it works: options for our data.**

| Model | Pros for our data | Cons for our data |
|---|---|---|
| **Gaussian process with Equation 1 as mean** | made for small data; uncertainty for every prediction; smooth, analytic slope | cost grows as N³ (4,320 points is manageable); falls back to the mean far from data; kernel choice |
| Monotonic / sign-constrained network | guarantees the physical trends everywhere, even above 200 °C | stronger constraints may cost accuracy; rate trend is mixed in the data, so it cannot be constrained |
| Symbolic regression | a compact, readable equation; easy to put in Fortran | search is slow; may overfit 36 curves; may not find a good form |
| Recurrent network (LSTM/GRU) | learns history, needed for unloading or cyclic loads | our data are monotonic only; more data needed; harder in a USERMAT |
| Random forest / gradient boosting | fast, strong on tables | piecewise-constant: slope zero or undefined, so no tangent; poor extrapolation |
| Global polynomial | simple | 56 terms for a cubic in 5 inputs; no physical signs (Q21) |

4. **In our project.** We used a hybrid (Equation 1 × exp(δ)) and compared it with a plain MLP (0.143 MPa test, 11.90 MPa unseen groups) and a control without Equation 1 (0.338 / 5.629 MPa) (numbers.json). Any alternative would be new, post-hoc work on training cases only; the submitted model stays locked (decision A3).

**Worked number.** A GP's main cost is inverting an N × N matrix: with N = 4,320 training points that is about 4,320³ ≈ 8 × 10¹⁰ operations, once, at training; prediction is then cheap.

**Exam answer: write this.**
1. Alternative: a Gaussian process regression with Equation 1 as its mean function.
2. Pros: works well with small data (36 curves); gives a predictive variance (uncertainty) at every point; smooth, analytic derivatives for the USERMAT tangent; keeps Equation 1's physics as the baseline.
3. Cons: training cost ∝ N³; far from data it reverts to Equation 1; the kernel must be chosen; slower than our 385-parameter network inside ANSYS.
4. Other options: a sign-constrained (monotonic) network to guarantee trends everywhere; symbolic regression for a compact equation; an LSTM if unloading or cyclic paths are needed.
5. Not tree models (random forest, boosting): their output is piecewise constant, so there is no usable slope for the consistent tangent.

**Common mistakes / what the examiner looks for.**
- Listing names without saying why they suit (or not) *our* data and the FE use.
- Forgetting the need for a derivative inside the USERMAT.

**Likely follow-up.**
- *How would you choose between them?* With the same protocol: training-only selection by the balanced score, lock, then test.
- *Would a GP fix the extrapolation above 200 °C?* It would at least show large uncertainty there, which is honest.

---

<a id="q43"></a>
### Q43. How would you quantify the uncertainty of your predictions for a safety-critical part? Is the ensemble spread of 0.104 MPa a confidence interval?  [4 marks · Likelihood: Low]
Why it may be asked: the report quotes the spread (report p. 15); Part A last year asked for "minimum performance requirements" in a safety-critical case, and this is the Part B version.

**Key idea.** No. The spread shows how much five copies trained from different random starts disagree. All five share the same data, the same Equation 1 and the same recipe, so they share the same biases. The actual test error (0.439 MPa) is about four times the spread. A real uncertainty needs a calibrated method and must include the input uncertainties (G(φ), toughness, load).

**Explanation.**

1. **The general concept.**
   - **Aleatoric uncertainty:** scatter in the data itself.
   - **Epistemic uncertainty:** lack of knowledge (too little data, wrong model form). An ensemble captures only part of it.
   - A **confidence (or prediction) interval** claims a coverage, for example "95 % of true values lie inside"; that must be checked on independent data.
2. **The equations.**
   - Ensemble spread: s = std_k(σ̂_k).
   - **Conformal prediction (Background):** take the errors on a separate calibration set; the 95th-percentile error q gives an interval σ̂ ± q with guaranteed coverage under exchangeability.
3. **How it works.**
   1. Model uncertainty: GP variance, Bayesian network or deep ensemble with bootstrapped data, then calibrate with conformal prediction.
   2. Input uncertainty: sample G(φ) between the Voigt and Mackenzie rules, K_mat over its band, the load, and run the FE/FAD chain (Monte Carlo).
   3. Report a design value, for example a lower percentile of the residual strength.
4. **In our project.**
   - Spread: mean 0.104 MPa, largest 0.338 MPa (numbers.json: SpreadMean, SpreadMax); members alone 0.390–0.478 MPa (numbers.json: MemberBest, MemberWorst).
   - Real test error: 0.439 MPa (numbers.json: TestMean), worst point 2.90 MPa (numbers.json: TestMaxAbs).
   - The CL check already treats toughness as a band (36–50 MPa√m) and reports a range, not one value (report p. 24).

**Worked number.** 0.439/0.104 ≈ **4.2**: the spread underestimates the real error by about four times.

**Exam answer: write this.**
1. No: the 0.104 MPa spread is the disagreement between 5 members trained from different seeds on the same data, model and recipe; it misses their shared bias. The real test error (0.439 MPa) is about 4 times larger.
2. For a safety-critical part: (a) model uncertainty with a GP, a Bayesian network or a bootstrapped ensemble; (b) calibrate it on independent data (conformal prediction) so that a stated interval really covers, say, 95 %.
3. Propagate input uncertainties through the FE and FAD chain by Monte Carlo: G(φ) (Voigt to Mackenzie), K_mat (36–50), load, mesh.
4. Design on a lower percentile, and flag extrapolation (our flags 2 and 4).
5. Validate against experiments; we have none.

**Common mistakes / what the examiner looks for.**
- Calling the spread "the uncertainty".
- Ignoring input uncertainty (G(φ), K_IC), which is larger than the model error here.

**Likely follow-up.**
- *Which uncertainty is largest in our bracket results?* The mesh (−9.8 %) and G(φ) (assumed), both far larger than the 0.4 MPa material-model error.

---

# 11. Basic materials physics

He likes fundamentals: "What is the role of dislocation density?", "What is the relation between grain size and toughness?", "What is the effect of grain size on plasticity?". For us the microstructure variable is porosity, but he may still ask the classics.

<a id="q44"></a>
### Q44. What is the role of dislocations and dislocation density in plastic deformation? Use equations and a schematic.  [4 marks · Likelihood: Medium]
Why it may be asked: asked of Team 6 directly and of Team 11 through Taylor's equation; our report explains softening and hardening only in terms of the curves (report p. 5), so he may test the underlying physics.

**Key idea.** Metals deform plastically because **dislocations**, line defects in the crystal, glide on slip planes. Each one that crosses a crystal shifts the two halves by one atomic spacing (the Burgers vector b). More dislocations means more obstacles to each other, so the flow stress rises with the square root of the dislocation density (Taylor). This is background; our data contain no dislocation density.

**Explanation (Background).**

1. **The general concept.**
   - A **dislocation** is a line where the crystal is mismatched. An **edge** dislocation is an extra half-plane of atoms; a **screw** dislocation is a spiral shift. b, the Burgers vector, gives the size and direction of the mismatch.
   - Moving a dislocation needs far less stress than shearing a whole plane at once, which is why real metals yield at about 1/1000 of the theoretical shear strength.
   - **Dislocation density ρ_d** (m⁻²) is the total dislocation length per unit volume: about 10¹⁰–10¹² m⁻² in annealed metal, up to about 10¹⁵–10¹⁶ m⁻² after heavy cold work (typical textbook values).
2. **The equations.**
   - **Schmid's law:** slip starts when the resolved shear stress τ = σ cos φ cos λ reaches the critical value τ_c.
   - **Orowan equation:** plastic shear rate γ̇ = ρ_m b v (ρ_m: mobile density; v: average dislocation speed).
   - **Taylor hardening:** τ = α G b √ρ_d, so σ = M α G b √ρ_d (α ≈ 0.2–0.5; M ≈ 3.06, the Taylor factor for FCC polycrystals).
3. **How it works.**
   - **Hardening:** during deformation dislocations multiply (for example at Frank–Read sources) and tangle into forests; ρ_d rises, so σ rises.
   - **Recovery and softening:** at higher temperature, dislocations climb and annihilate, and new grains can form (recrystallisation); ρ_d falls, so the flow stress falls.
   - Aluminium is FCC, with 12 slip systems {111}⟨110⟩, so it is ductile.
   - *Schematic (describe in words):* a block with an extra half-plane of atoms ending at a ⊥ symbol; a shear stress arrow on top; the ⊥ moves to the right; at the end the top half has shifted by one step b.
4. **In our project.** We have no dislocation-density variable. Two links:
   - Taylor's σ ∝ G matches our G term: q = 0.717 for Equation 1 alone (numbers.json: Eqq) (Q25).
   - Taylor hardening predicts stress rising with strain; all our curves fall (report p. 14). That would need ρ_d to fall (recovery) or damage, which we cannot confirm (Q27).

**Worked number (Background, typical values).** For aluminium, α = 0.3, G = 25,300 MPa, b = 0.286 nm, M = 3.06 and ρ_d = 10¹⁴ m⁻²: τ = 0.3 × 25,300 × 0.286 × 10⁻⁹ × 10⁷ = 21.7 MPa, so σ = 3.06 × 21.7 ≈ **66 MPa**. At ρ_d = 10¹⁵ m⁻², σ is √10 times larger, about 210 MPa.

**Exam answer: write this.**
1. Plastic flow = glide of dislocations (line defects, Burgers vector b) on slip planes when the resolved shear stress reaches τ_c (Schmid: τ = σ cos φ cos λ).
2. Strain rate: Orowan γ̇ = ρ_m b v.
3. Strength: Taylor τ = αGb√ρ_d, σ = MαGb√ρ_d: more dislocations → more interactions → higher flow stress.
4. Work hardening: dislocations multiply and tangle (ρ_d from ~10¹² to ~10¹⁵ m⁻²). Recovery and recrystallisation at high temperature lower ρ_d → softening.
5. Example (Al, ρ_d = 10¹⁴ m⁻²): σ ≈ 66 MPa.
6. Our link: Taylor's σ ∝ G matches our [G/G₀]^q term (q = 0.717). Our data soften, the opposite of Taylor hardening; the cause is unknown.
(Draw the edge-dislocation schematic.)

**Common mistakes / what the examiner looks for.**
- No equation. He asked for "equations and/or schematic".
- Saying dislocations are "cracks". They are not.

**Likely follow-up.**
- *Why √ρ_d?* The average spacing between dislocations is 1/√ρ_d, and the stress to bow a dislocation between obstacles ∝ Gb/spacing.
- *How does grain size enter?* Grain boundaries block dislocations: Hall–Petch, σ_y = σ₀ + k_y d^(−1/2).

---

<a id="q45"></a>
### Q45. Why does porosity lower stiffness and strength?  [4 marks · Likelihood: Medium]
Why it may be asked: our report's motivation says "as porosity rises, the shear modulus G and Young's modulus E can fall by a larger percentage than the density" (report p. 3); he may ask why.

**Key idea.** Pores carry no load. So (1) less material carries the force, (2) the stress flows around the pores and concentrates at their edges, and (3) the whole solid becomes more compliant. Stiffness falls faster than density because of the concentration around each pore. Strength falls because yielding and cracks start at the pore edges, and the largest pore acts like a ready-made crack.

**Explanation (Background).**

1. **The general concept.**
   - **Net section:** the load-bearing area falls roughly as (1 − φ).
   - **Stress concentration:** an isolated spherical pore raises the local stress by a factor of about 2 (the classical spherical-cavity solution); a sharp, flat lack-of-fusion void much more.
   - **Damage:** under tension, pores grow and join (porous plasticity, Q11); under cycles, cracks start at the largest pore.
2. **The equations.**
   - Voigt upper bound: G = G₀(1 − φ) (slope −1).
   - Dilute spherical pores (Mackenzie 1950): G = G₀(1 − 1.88φ) at ν = 0.33 (slope −1.88).
   - Foams (Gibson and Ashby, *Cellular Solids*): E/E_s ≈ (ρ/ρ_s)², σ/σ_s ≈ 0.3(ρ/ρ_s)^1.5; valid only for high porosity, not for our φ < 8 %.
3. **How it works.** The concentration around each pore makes the solid more compliant than the simple area loss suggests, so the stiffness slope (−1.88) is steeper than density's (−1).
4. **In our project.**
   - The data show only a small density effect on flow stress (0.34 %; Q37), because density and G were varied separately.
   - With the assumed Voigt rule (D5), the bracket stiffness falls 7.85 % and the peak 3.38 % from φ = 0 to 7.85 % (numbers.json: GphiStiffChangePct, GphiPeakChangePct). Real pores would lower them more.
   - Pores as flaws: our CL check uses literature toughness without a porosity dependence (decision F1).

**Worked number.** Relative stiffness at φ = 7.85 %: Voigt 1 − 0.0785 = **0.92** (−7.85 %); Mackenzie 1 − 1.88 × 0.0785 = **0.85** (−14.8 %). The density falls only 7.85 %.

**Exam answer: write this.**
1. Pores carry no load: the load-bearing area falls roughly as (1 − φ).
2. Stress flows around each pore and concentrates at its edge (about ×2 for a sphere, more for sharp lack-of-fusion voids), so yielding starts there.
3. Stiffness therefore falls faster than density: Voigt bound G = G₀(1 − φ) (slope −1); spherical pores G = G₀(1 − 1.88φ). At φ = 7.85 %: −7.85 % vs −14.8 %.
4. Strength and especially ductility, toughness and fatigue fall because cracks start at pores; the largest pore acts as an initial flaw.
5. In our data, the density variable alone changed flow stress by 0.34 %; with G coupled (Voigt) the bracket peak fell 3.38 %, a lower estimate.

**Common mistakes / what the examiner looks for.**
- Only "less material". Include stress concentration.
- Using Gibson–Ashby for low porosity.

**Likely follow-up.**
- *Which pores are worst?* Large, irregular lack-of-fusion voids near the surface, oriented across the load.
- *Why did our model not show the stress concentration?* It is homogenised; pores are not resolved (Q8).

---

<a id="q46"></a>
### Q46. How do temperature and strain rate change the flow stress of a metal? Do our data follow these trends?  [4 marks · Likelihood: Medium]
Why it may be asked: our model has temperature and rate terms (report p. 9), and the data show a rate trend that changes sign along the curve (report p. 14, Figure 6).

**Key idea.** Plastic flow needs dislocations to overcome obstacles, partly helped by thermal vibration. Higher temperature gives more help, so the flow stress falls. A faster rate gives less time for that help, so the flow stress rises. Our data follow the temperature trend everywhere. The rate trend holds at the start of each curve, but faster cases soften faster, so at large strain the order reverses at 30 °C.

**Explanation.**

1. **The general concept (Background).** **Thermal activation:** the rate of a thermally activated process follows an Arrhenius law. For dislocations, ε̇ = ε̇₀ exp[−(Q − τV)/kT]: the stress τ lowers the energy barrier Q (V is the activation volume, k Boltzmann's constant, T absolute temperature). Higher T or lower ε̇ means a lower stress is enough.

   The **Zener–Hollomon parameter** Z = ε̇ exp(Q/RT) combines both: a higher Z means a higher flow stress.
2. **The equations in our model.**
   - Rate factor: [1 + C ln(ε̇/10⁻⁵)], C = 0.0292.
   - Temperature factor: [1 − T*ᵐ], T* = (T − 30)/570, m = 1.11.
3. **How it works.** As T rises, T* rises, so [1 − T*ᵐ] falls. As ε̇ rises, ln ε̇* rises, so [1 + C ln ε̇*] rises.
4. **In our project.**
   - Temperature: stress fell with temperature at all 2,579 checked points in 30–200 °C (report p. 19). 30 → 100 °C lowers it by 10.01 % (report p. 19, Figure 12).
   - Rate: at the study point, 10⁻⁵ → 10⁻³ s⁻¹ raises the first-strain stress by 25.4 % but lowers the end stress by 15.9 % (sensitivity_study_point.json). At 30 °C the curves of different rates cross near 6 % strain (complete-study-guide.md §7), so rate was not included in the sign checks.
   - Softening grows with temperature: end/start 0.71 at 30 °C, 10⁻⁵ s⁻¹ against 0.20 at 200 °C, 10⁻⁴ s⁻¹ (report p. 14).

**Worked number.** Equation 1 alone: two decades of rate raise the stress by C ln 100 = 0.0292 × 4.605 = **13.4 %**; 200 °C lowers it by the factor 1 − 0.298^1.113 = **0.74** (−26 %) compared with 30 °C.

**Exam answer: write this.**
1. Dislocation motion is thermally activated: ε̇ = ε̇₀ exp[−(Q − τV)/kT].
2. Higher T → more thermal help → lower flow stress (thermal softening; also recovery at high T).
3. Higher ε̇ → less time for thermal help → higher flow stress (rate sensitivity); both combine in Z = ε̇ exp(Q/RT).
4. Our Equation 1: [1 + C ln(ε̇/10⁻⁵)] with C = 0.0292 (+13.4 % over 10⁻⁵ → 10⁻³) and [1 − T*ᵐ] with m = 1.11 (−26 % at 200 °C).
5. Data: stress falls with T at every checked point (30 → 100 °C: −10 %). Rate raises the start (+25 % at the study point) but faster cases soften faster, so at large strain the order reverses (−16 %); curves cross at about 6 % strain at 30 °C.

**Common mistakes / what the examiner looks for.**
- Saying "higher rate always means higher stress": not at large strain in our data.
- Confusing thermal softening with thermal stress (expansion).

**Likely follow-up.**
- *Why might faster cases soften faster?* Unknown in our data; possible causes include rate-dependent damage in the generator's model.
- *Is 10⁻³ s⁻¹ "dynamic"?* No; 10⁻⁵–10⁻³ s⁻¹ is quasi-static, so adiabatic heating is negligible.

---

<a id="q47"></a>
### Q47. What defects does LPBF produce, and how do they and grain size affect fracture toughness?  [4 marks · Likelihood: Medium]
Why it may be asked: Team 7 was asked "What is the relationship between grain size and toughness?"; our report lists LPBF defects (report p. 3) and uses toughness values that depend on build orientation (report p. 24).

**Key idea.** LPBF can leave gas pores, lack-of-fusion voids, keyhole pores, unmelted powder, rough surfaces, residual stress and direction-dependent grains. Pores and voids lower fracture toughness because they give a crack an easy path; lack-of-fusion voids between layers make the toughness depend on direction. Finer grains usually raise strength and, in many alloys, toughness, because grain boundaries deflect and blunt cracks. We had no grain or defect data, so our toughness is a literature band.

**Explanation (Background unless stated).**

1. **The general concept.**
   - **Fracture toughness K_IC** (MPa√m) is a material's resistance to crack growth under mode I.
   - LPBF defects (report p. 3): **gas pores** (round, from trapped gas); **keyhole pores** (from too much energy: a deep vapour cavity collapses); **lack-of-fusion voids** (irregular, between tracks or layers, from too little energy).
2. **The equations.** K_I = Yσ√(πa). A pore near the tip effectively lengthens a, so K_I rises for the same load. Hall–Petch: σ_y = σ₀ + k_y d^(−1/2).
3. **How it works.**
   - **Grain size and toughness:** finer grains mean more boundaries that a crack must cross or turn at, which uses energy; in steels, grain refinement raises both strength and toughness and lowers the ductile–brittle transition temperature. In ductile FCC aluminium alloys, toughness is controlled more by particles and voids, where cracks start by void growth.
   - **Pores:** they cut the ligament ahead of the crack and join with it.
   - **Anisotropy:** layers and columnar grains make K_IC depend on the crack plane relative to the build direction.
4. **In our project.**
   - K_mat band 36–50 MPa√m from published LPBF AlSi10Mg tests: Hitzler et al. 40–60 MPa√m over six build orientations; AlRedha et al. 35.9, 40.5 and 49.8 MPa√m for three orientations; Paul et al. about 20–30 MPa√m (report p. 24).
   - No K_IC(φ) relation was found, so none was invented (decision F1).
   - Sensitivity: with K_mat = 20 MPa√m, CL at 35.9 kN would be 23.4–23.5 mm instead of > 30 mm (numbers.json: ClLowKMin, ClLowKMax).

**Worked number.** For a fixed load and Y, a_c ∝ K_IC². Halving the toughness from 40 to 20 MPa√m cuts the critical crack length by a factor of **4** in the LEFM limit.

**Exam answer: write this.**
1. LPBF defects: gas pores, keyhole pores (too much energy), lack-of-fusion voids (too little energy), unmelted powder, surface roughness, residual stress, columnar grains along the build direction.
2. Pores and voids lower K_IC: they shorten the ligament and link with the crack tip; lack-of-fusion voids between layers make K_IC depend on direction (published LPBF AlSi10Mg: 35.9 to 49.8 MPa√m by orientation).
3. Grain size: finer grains raise yield strength (Hall–Petch, d^(−1/2)) and, in many alloys, toughness, because boundaries deflect and blunt cracks (in steels they also lower the ductile–brittle transition). In ductile aluminium, voids and particles matter more.
4. a_c ∝ K_IC²: halving toughness quarters the critical crack size.
5. Our project: no grain or K_IC(φ) data, so K_mat = 36–50 MPa√m at every porosity; at 20 MPa√m CL would fall to about 23.5 mm.

**Common mistakes / what the examiner looks for.**
- Claiming "finer grains always increase toughness" without the conditions.
- Inventing a K_IC(φ) law.

**Likely follow-up.**
- *Why is LPBF material anisotropic?* Layer-by-layer build, columnar grains growing along the heat flow, and defects lying between layers.
- *Does heat treatment help?* Background: it can relieve residual stress and change the Si network, changing strength and ductility; we have no heat-treatment data.

---

# 12. Scope, limits and framing

Team 3 was asked: "Is the temperature variation included? If not, how did you analyse …?" Our report's own Chapter 7 lists our limits, so he may pick any of them.

<a id="q48"></a>
### Q48. Is temperature variation included in your bracket analysis? Your research question says "at the temperatures and loading rates it may experience in service".  [4 marks · Likelihood: Medium]
Why it may be asked: same style as Team 3's question; our research question (report p. 3) mentions service temperatures and rates, but every bracket run used one condition (report p. 11).

**Key idea.** Partly. The **material model** includes temperature (30–200 °C) and strain rate (10⁻⁵–10⁻³ s⁻¹). But every **bracket** run used one condition, 100 °C and 10⁻⁴ s⁻¹, with no thermal stress. So we answered the research question at one service-like condition only. Flight temperatures of −55 to +70 °C are partly outside our data, which is listed as future work.

**Explanation.**

1. **The general concept.** Temperature can enter an FE analysis in two ways: as a **material condition** (properties depend on T) and as a **load** (thermal expansion causes thermal stress). A fully coupled thermal–structural analysis solves both together.
2. **The equations.** T* = (T − 30)/570, clipped at 0 below 30 °C. Thermal strain (Background): ε_th = α_th ΔT, not in our model.
3. **How it works.** Our USERMAT can take T as a constant (constant 1) or from the analysis temperature field (constant 6 = 1). Its thermal tangent terms are zero, so it is not meant for coupled thermal–structural steps (`umat/README.md`).
4. **In our project.**
   - Bracket runs: all at 100 °C, 10⁻⁴ s⁻¹ (report p. 11).
   - Material-level evidence: going from 30 to 200 °C lowers the study-point curve mean by 31 % (sensitivity_study_point.json), so temperature would matter for the bracket.
   - Service range: the report proposes −55 °C (cruise) to +70 °C (hot runway) as future work (report p. 27). Below 30 °C the model has no data: T* is clipped to 0 (so −55 °C is treated like 30 °C) and the USERMAT sets flag 2.

**Worked number.** T* at −55 °C = (−55 − 30)/570 = −0.149 → clipped to **0**, the same as 30 °C: the model cannot show any extra strength at low temperature.

**Exam answer: write this.**
1. The material model includes temperature (30–200 °C) and rate (10⁻⁵–10⁻³ s⁻¹): 30 → 200 °C lowers the flow-stress curve by about 31 %.
2. But all bracket runs used one condition: 100 °C, 10⁻⁴ s⁻¹; no thermal expansion, no temperature field, no rate change.
3. So the bracket results answer the research question at one condition only; we did not analyse a flight temperature history.
4. Flight temperatures (−55 to +70 °C) are partly outside the data: below 30 °C, T* is clipped to 0 and the USERMAT flags it.
5. Next: run the bracket at 30, 100 and 200 °C and all three rates; extend the data below 30 °C; use a coupled thermal–structural analysis if thermal stresses matter.

**Common mistakes / what the examiner looks for.**
- Claiming the bracket was analysed "at service temperatures".
- Confusing the material's temperature dependence with thermal stress.

**Likely follow-up.**
- *Why 100 °C?* It is the middle temperature of the data, with all three rates and all nine ρ/G pairs available.
- *Could the USERMAT take a temperature field?* Yes (constant 6 = 1), but its thermal tangent terms are zero, so it suits sequential, not fully coupled, analyses.

---

<a id="q49"></a>
### Q49. What are the main limits of your study?  [4 marks · Likelihood: High]
Why it may be asked: our report has a whole chapter of "Potential Errors" (report p. 26), and an honest list of limits is what he rewards.

**Key idea.** Our model reproduces the supplied simulations well, but nothing is checked against experiments. The test is not blind, and the units were confirmed by the user without generator documentation. Nothing is validated above 200 °C, the strain is total strain, and G(φ) is assumed. The softening makes post-yield bracket forces mesh dependent, and the critical flaw length is a bound at a capability-based load.

**Explanation.**

1. **The general concept.** Every model has a **domain of validity**: the conditions under which its evidence holds. Stating the limits tells the reader where the model can be trusted.
2. **The limits, with evidence.**

| Limit | What it means | Source |
|---|---|---|
| Not a blind test | The 37 test cases were explored in earlier project stages, though excluded from fitting and selection | report p. 26 |
| Simulations, not experiments | Nothing is experimentally validated; the generator's solver and law are unknown (Q2) | report p. 26; `docs/open-questions.md` |
| Units | °C, s⁻¹, MPa, kg/m³ confirmed by the user (decision D1); no generator documentation | report p. 26; `docs/decisions.md` |
| Extrapolation | No data above 200 °C, and none will be added (D3); 200 °C, 10⁻⁵ s⁻¹ rests on one case; the weakest test condition (30 °C, 10⁻⁴ s⁻¹) has one training case | report p. 26 |
| Strain definition | Total strain E11 treated as plastic strain; ν = 0.33 assumed; flow stress held flat beyond 0.0999 (102 elements at 2 mm) | report p. 26 |
| G(φ) | Assumed Voigt upper bound, so coupled porosity effects are a lower estimate | report p. 26 |
| Mesh dependence | Halving the elements changes the peak by −9.8 %, more than any porosity effect | report p. 26; numbers.json: BrMeshPeakChangePct |
| Study-point G | 24541 MPa (density-only runs) vs 24288 MPa (coupled runs) at φ = 4 %; initial flow stress differs by 0.27 % | report p. 26 |
| Crack model | 2D section; ±3 % collapse scatter; first yield 28.5 kN on the finer mesh; no service load; no K_IC(φ) | report p. 26 |
| Reproducibility | Exact on Linux/Python 3.13; a Windows/Python 3.14 retrain gave 0.4350 vs 0.4386 MPa | report p. 26 (this value is not in a repository file) |

3. **How it works.** For each limit, say what it affects and what would remove it.
4. **In our project.** The same list is in `docs/open-questions.md` (Q2, Q4, Q5, Q7–Q9) and in the README's "Limits".

**Worked number.** The model error (0.439 MPa ≈ 0.4 % of the stress) is far smaller than the mesh effect on the bracket peak (−9.8 %) or the assumed-G effect (−3.38 %). So the bracket's uncertainty is dominated by the FE and the assumptions, not by the ML model.

**Exam answer: write this.**
1. Simulated data only: nothing is experimentally validated; the generator's solver and constitutive model are unknown.
2. Units confirmed by the user, with no generator documentation; density stands for porosity (φ = 1 − ρ/2700).
3. Not a blind test (the 37 cases were explored earlier); the group errors were used in selection.
4. No data above 200 °C (300 °C curves are unvalidated); the weakest condition has one training case.
5. Total strain used as plastic strain; ν assumed; flow stress held flat beyond ε = 0.0999.
6. G(φ) assumed (Voigt upper bound): coupled porosity effects are a lower estimate.
7. Softening → post-yield bracket forces depend on the mesh (−9.8 % peak); 100.5 kN is not a strength.
8. CL > 30 mm is a bound at a capability-based load (35.9 kN), with literature toughness and a 2D section.

**Common mistakes / what the examiner looks for.**
- Listing limits without saying what each affects.
- Saying "validated".

**Likely follow-up.**
- *Which limit matters most?* For the bracket, the mesh dependence and the assumed G(φ); for the material, the missing experiments.
- *Note on our submitted report:* the contents list references on pp. 28–29, but the 27-page copy we have ends at p. 27. If the examiner asks for a source (for example Hitzler, AlRedha or Paul for toughness, or Mackenzie for −1.88), be ready to name it in words.

---

<a id="q50"></a>
### Q50. Why is your project "multiscale"? Name the scales and say what passes between them.  [4 marks · Likelihood: High]
Why it may be asked: the course is *Multiscale Modelling of Materials using ML*; our report argues the need on p. 10 and draws the chain in Figure 2 (p. 9).

**Key idea.** Pores are micrometres across, while the bracket is about 230 mm, so the two cannot be solved in one model. We used **sequential (hierarchical) multiscale modelling with ML scale bridging**: small-scale simulations give the porous material's stress–strain response; the JC-PINN learns it; the USERMAT carries it into every integration point of the bracket; the bracket results feed a fracture check.

**Explanation.**

1. **The general concept.** **Multiscale modelling** links models at different length (and time) scales, so that information from a small scale sets the behaviour at a larger one. **Sequential** coupling passes information once, upwards (small scale first, then the component). **Concurrent** coupling (for example FE²) solves both scales together. ML can act as the **bridge**: a fast surrogate for the small-scale response.
2. **The chain.**

```
 Micro (µm)              Meso / RVE               Material point            Component (230 mm)          Decision
 pores, melt-pool    →   73 supplied            →  JC-PINN surrogate      →  ANSYS USERMAT bracket    →  CL check
 structure               simulations:              σ(T, ε̇, ρ, G, ε)          7,304 SOLID186, 100 °C,     BS 7910 FAD,
 (porosity φ)            Svm(E11) at T, ε̇, ρ, G     5-16-16-1 × 5,           1e-4 /s, φ = 0/4/7.85 %     K_mat 36–50 MPa√m
                         (homogenised)              0.439 MPa test RMSE      reaction, stress, EQPS      CL > 30 mm at 35.9 kN
   passes up:  φ → ρ, G          curves → learned law      σ_y, H at each point        K_I(a), P_C(a, φ) → CL
```

3. **How it works.** Each arrow passes a smaller set of numbers:
   - the microstructure becomes two variables (ρ, G);
   - 73 curves become one smooth law;
   - the law becomes a stress and a tangent at each integration point;
   - the bracket becomes K_I and P_C for the fracture check.
4. **In our project.**
   - Scale separation: µm pores against a 230 mm bracket; resolving every pore would need billions of elements (report p. 10).
   - Microstructure controls properties: pores change density, stiffness and flow stress (report p. 10).
   - Different physics at each scale: softening, temperature and rate at a material point; load path, R10 stress concentration and cracks in the bracket (report p. 10).
   - Speed: the network gives a stress directly at every integration point and load step (report p. 10).
   - Honest limit: we did not solve the micro or RVE scale ourselves; we used supplied simulations whose set-up is unknown (open question Q2).

**Worked number.** Bracket/pore size ratio: 230 mm/50 µm ≈ **4,600** (with an illustrative 50 µm pore size; our pores were never measured).

**Exam answer: write this.**
1. Pores (µm) are about 4,000 times smaller than the bracket (230 mm): one model cannot resolve both.
2. Sequential multiscale with ML bridging: micro (pores) → RVE-type simulations (73 homogenised Svm–E11 curves at T, ε̇, ρ, G) → JC-PINN surrogate σ(T, ε̇, ρ, G, ε) → ANSYS USERMAT at every integration point of the bracket → crack check (BS 7910 FAD).
3. What passes up: φ → (ρ, G); curves → a learned law (0.439 MPa error); flow stress and slope → bracket stress, reaction and plastic strain; K_I(a) and P_C(a, φ) → critical flaw length.
4. Why ML: the solver needs a stress at thousands of points every step; the network is fast and differentiable.
5. Limit: we did not model the microstructure ourselves; the RVE data were supplied without documentation.
(Draw the chain as five boxes with arrows.)

**Common mistakes / what the examiner looks for.**
- Calling it multiscale without naming the scales and what passes between them.
- Claiming we "simulated the pores".

**Likely follow-up.**
- *Is it concurrent or sequential?* Sequential: the small-scale data were condensed offline into the JC-PINN.
- *What would FE² cost?* An RVE solve at every integration point of 7,304 elements at every iteration: far too expensive here.

---

<a id="coverage-check"></a>
# Coverage check

## Every category has at least two predicted questions with full answers

| Category (from Step 1) | Team 8 questions |
|---|---|
| C1 User material and FE numerics | Q1, Q2, Q3, Q4, Q5, Q6, Q7 |
| C2 Heterogeneous microstructure in FEM | Q8, Q9, Q10, Q11 |
| C8 Mesh, element type, symmetry (and boundary conditions) | Q12, Q13, Q14, Q15 |
| C7 Explain a figure or result | Q16, Q17, Q18, Q19 |
| C3 Constitutive law: choice and meaning | Q20, Q21, Q22, Q23, Q24, Q25, Q26 |
| C6 Statements from the report | Q27, Q28, Q29, Q30, Q31, Q32, Q33, Q34, Q35 |
| C5 Ranking input features | Q36, Q37 |
| C4 Fitted equation against a stated property | Q38, Q39 |
| Critical flaw length (from our report) | Q40, Q41 |
| C9 Alternative ML models | Q42, Q43 |
| C10 Basic materials physics | Q44, Q45, Q46, Q47 |
| C11 Scope ("is X included?") and limits | Q48, Q49, Q50 |

Nine-mark answers: Q4, Q11, Q12, Q16, Q17, Q27, Q37, Q40 (eight).

## Every Part B question from last year maps to at least one Team 8 question

| Last year | In short | Team 8 question(s) |
|---|---|---|
| T1 Q1 | Explain an equation from the report | Q20, Q24 |
| T1 Q2 | Et in the UMAT | Q1, Q3 |
| T1 Q3 | Write and describe JC | Q20 |
| T1 Q4 | Meshing statement (tet, seed 5) | Q13 |
| T1 Q5 | Uniform stress where failure expected | Q17, Q16 |
| T2 Q1 | Jacobian for plasticity | Q1 |
| T2 Q2 | Heterogeneous microstructure | Q8 |
| T2 Q3 | Minimum polynomial degree | Q21 |
| T2 Q4 | Tet vs hex, with schematic and equation | Q13 |
| T2 Q5 | Counter-intuitive grain-size trend (Hall–Petch) | Q37, Q25 |
| T3 Q1 | Et in the UMAT | Q1, Q3 |
| T3 Q2 | Is temperature included? | Q48 |
| T3 Q3 | Heterogeneous microstructure | Q8 |
| T3 Q4 | Explain a conclusion; how was it measured? | Q29, Q48 |
| T3 Q5 | Odd values in a figure | Q18, Q16 |
| T4 Q1 | Et in the UMAT | Q1, Q3 |
| T4 Q2 | Reason for the chosen law | Q20, Q21 |
| T4 Q3 | Hall–Petch vs the ML equation | Q25 |
| T4 Q4 | Rank the inputs | Q36 |
| T4 Q5 | Justify a conclusion; extend the framework | Q11, Q40 |
| T5 Q1 | Jacobian for plasticity | Q1 |
| T5 Q2 | Heterogeneous microstructure | Q8 |
| T5 Q3 | Yield 300 MPa vs the equation | Q38, Q39 |
| T5 Q4 | Effect of the microstructure variable on plasticity | Q37, Q45 |
| T5 Q5 | Irregular, spiky curves | Q19, Q27 |
| T6 Q1 | Dislocation density | Q44 |
| T6 Q2 | JC vs polynomial | Q21 |
| T6 Q3 | Et in the UMAT | Q1, Q3 |
| T6 Q4 | Symmetry | Q14 |
| T6 Q5 | Summarise effects with a stress contour | Q17, Q16 |
| T7 Q1 | Grain size and toughness | Q47 |
| T7 Q2 | Material Jacobian | Q1 |
| T7 Q3 | Heterogeneous microstructure | Q8 |
| T7 Q4 | Rank the inputs | Q36 |
| T7 Q5 | Mesh size and type (9) | Q12 |
| T9 Q1 | Alternative ML model | Q42 |
| T9 Q2 | ML law into the UMAT: flowchart | Q2 |
| T9 Q3 | Heterogeneous microstructure | Q8 |
| T9 Q4 | Rank the inputs | Q36 |
| T9 Q5 | Mesh size and type (9) | Q12 |
| T11 Q1 | Taylor vs the ML equation | Q25, Q44 |
| T11 Q2 | ML law into the UMAT: flowchart | Q2 |
| T11 Q3 | Heterogeneous microstructure | Q8 |
| T11 Q4 | Rank the inputs | Q36 |
| T11 Q5 | Mesh size and type (9) | Q12 |
| T12 Q1 | Alternative ML model | Q42 |
| T12 Q2 | ML law into the UMAT: flowchart | Q2 |
| T12 Q3 | Heterogeneous microstructure | Q8 |
| T12 Q4 | Yield 300 MPa vs the equation | Q38 |
| T12 Q5 | Mesh size and type (9) | Q12 |

All 50 of last year's Part B questions map to at least one Team 8 question.

## Readability check (2 December 2026)

Three answers were chosen at random (Python `random.seed(20261203)`, `sample(range(1, 51), 3)` → Q3, Q9, Q12) and re-read as a second-year student would. Fixes made:

- **Q3:** the term "localise" was used before it was defined; it now says "concentrate in a narrow band". One long "why" line was split.
- **Q9:** "integration point" and "periodic boundary conditions" were used without definitions; one-sentence definitions were added.
- **Q12:** five sentences over 30 words were split; "ellipticity" is now explained in plain words; "EQPS" is spelled out; the three regularisation methods are a list.

All four files were then scanned for sentences of 44 words or more. Every prose sentence found was split or turned into a list. Lines that are formula chains in worked numbers were left as they are.

---

<a id="numbers-check"></a>
# Numbers check

Every project number quoted in this file, with its source. `scripts/check_endsem_pack.py` re-reads each source marked `numbers.json:`, `sensitivity:`, `recomputed:` or `csv:` and confirms the value as printed (to the printed precision); it also confirms that the value appears in this file. Rows marked "read" were checked by hand against the named file or report page on 2 December 2026.

**Result of the check:** all automatic rows pass (run `python scripts/check_endsem_pack.py`). No mismatch was found between the report and the repository for any number used here. Three points are flagged instead:

1. **Report-only number.** The Windows/Python 3.14 retrain value, 0.4350 MPa (report p. 26), is not stored in any repository file. It is quoted only as "report p. 26".
2. **Missing reference pages.** The report's contents list references on pp. 28–29, but the 27-page copy ends at p. 27 (see Q49).
3. **Stale wording in the repository.** `docs/spec.md` (§8–9) still says the units are "inferred", and the caveats in `reports/jc_pinn_20261107/porosity_analysis.json` say the density mapping is "unconfirmed". Both are superseded by decisions D1 and D2 (user-confirmed). This pack follows the decisions. The locked folder is not edited.

### From `report/numbers.json`

| Value | Meaning | Source | Check |
|---|---|---|---|
| 0.439 | JC-PINN mean curve RMSE, 37 test cases (MPa) | numbers.json: TestMean | auto |
| 0.395 | median curve RMSE (MPa) | numbers.json: TestMedian | auto |
| 0.841 | worst curve RMSE (MPa) | numbers.json: TestWorst | auto |
| 10 | case with the worst RMSE | numbers.json: TestWorstCase | auto |
| 0.99952 | R² over all test points | numbers.json: TestRsq | auto |
| 94.9 | % of test points within ±1 MPa | numbers.json: TestWithinOne | auto |
| 80.2 | % of test points within ±0.5 MPa | numbers.json: TestWithinHalf | auto |
| +0.009 | mean signed error (MPa) | numbers.json: TestBias | auto |
| 17 | test cases predicted high | numbers.json: CasesHigh | auto |
| 20 | test cases predicted low | numbers.json: CasesLow | auto |
| 0.356 | training-set fit (MPa) | numbers.json: TrainFit | auto |
| 0.327 | test MAE (MPa) | numbers.json: TestMAE | auto |
| 0.38 | MAE as % of the stress | numbers.json: TestMeanPct | auto |
| 2.90 | largest single-point test error (MPa) | numbers.json: TestMaxAbs | auto |
| 4,440 | test points | numbers.json: TestPoints | auto |
| 7.37 | Equation 1 alone, test (MPa) | numbers.json: TestEq | auto |
| 17 | improvement factor over Equation 1 alone | numbers.json: Improvement | auto |
| 13.95 | Equation 1 alone, unseen groups (MPa) | numbers.json: EqGroups | auto |
| 2.098 | selected model, case CV (MPa) | numbers.json: SelCV | auto |
| 6.235 | selected model, unseen groups (MPa) | numbers.json: SelGroups | auto |
| 4.166 | selected model, balanced score (MPa) | numbers.json: SelScore | auto |
| 14 | candidate settings | numbers.json: Settings | auto |
| 37 | selection run time (minutes) | numbers.json: RunMinutes | auto |
| 0.338 | control without Equation 1, test (MPa) | numbers.json: CtrlTest | auto |
| 5.629 | control, unseen groups (MPa) | numbers.json: CtrlGroups | auto |
| 0.143 | plain MLP (2 Nov), test (MPa) | numbers.json: SingleTest | auto |
| 11.90 | plain MLP, unseen groups (MPa) | numbers.json: SingleGroups | auto |
| 148.77 | A, Equation 1 alone (MPa) | numbers.json: EqA | auto |
| 526.23 | B, Equation 1 alone (MPa) | numbers.json: EqB | auto |
| 0.828 | n, Equation 1 alone | numbers.json: Eqn | auto |
| 0.0292 | C, Equation 1 alone | numbers.json: EqC | auto |
| 1.11 | m, Equation 1 alone | numbers.json: Eqm | auto |
| 0.717 | q, Equation 1 alone | numbers.json: Eqq | auto |
| 0 | r, Equation 1 alone | numbers.json: Eqr | auto |
| 87.72 | A inside the JC-PINN (MPa) | numbers.json: PinnA | auto |
| 424.64 | B inside the JC-PINN (MPa) | numbers.json: PinnB | auto |
| 0.0518 | C inside the JC-PINN | numbers.json: PinnC | auto |
| 2.74 | m inside the JC-PINN | numbers.json: Pinnm | auto |
| 0.911 | q inside the JC-PINN | numbers.json: Pinnq | auto |
| 385 | parameters per network | numbers.json: Params | auto |
| 4,096 | collocation points | numbers.json: Colloc | auto |
| 1,500 | Adam steps | numbers.json: AdamSteps | auto |
| 0.005 | Adam learning rate | numbers.json: AdamLR | auto |
| 2,500 | L-BFGS iterations (maximum) | numbers.json: LbfgsIter | auto |
| 0.104 | mean ensemble spread (MPa) | numbers.json: SpreadMean | auto |
| 0.338 | largest ensemble spread (MPa) | numbers.json: SpreadMax | auto |
| 0.390 | best single member, test (MPa) | numbers.json: MemberBest | auto |
| 0.478 | worst single member, test (MPa) | numbers.json: MemberWorst | auto |
| 0.466 | mean \|δ\| on the test set (quoted as 0.47) | numbers.json: DeltaMean | auto |
| 0.34 | porosity effect in the data, φ 0 → 7.85 % (%) | numbers.json: PorData | auto |
| 0.30 | the same, in MPa | numbers.json: PorMPa | auto |
| 0.31 | porosity effect, JC-PINN (%) | numbers.json: PorModel | auto |
| 0.25 | data porosity effect at 30 °C (%) | numbers.json: PorDataThirty | auto |
| 0.53 | data porosity effect at 200 °C (%) | numbers.json: PorDataTwoHundred | auto |
| 0.18 | JC-PINN porosity effect at 30 °C (%) | numbers.json: PorModelThirty | auto |
| 0.26 | JC-PINN porosity effect at 100 °C (%) | numbers.json: PorModelHundred | auto |
| 0.60 | JC-PINN porosity effect at 200 °C (%) | numbers.json: PorModelTwoHundred | auto |
| 5.45 | G effect over its range (%) | numbers.json: PorG | auto |
| 16 | G effect ÷ density effect, data | numbers.json: PorRatio | auto |
| 72 | density-only pairs | numbers.json: PorPairs | auto |
| 0.041 | porosity exponent implied by the data | numbers.json: PorImpliedR | auto |
| 0.95 | data–model correlation, all 72 pairs | numbers.json: PorCorr | auto |
| 0.97 | data–model correlation, 24 full-range pairs | numbers.json: PorFullCorr | auto |
| −0.17 | bracket peak change, density only (%) | numbers.json: PorDensPeakChangePct | auto |
| 19 | G vs density on the bracket peak, per % input | numbers.json: PorBrGOverDens | auto |
| −3.38 | bracket peak change, G coupled (%) | numbers.json: GphiPeakChangePct | auto |
| −5.12 | force at 2 mm change, G coupled (%) | numbers.json: GphiFinalChangePct | auto |
| −7.85 | stiffness change, G coupled (%) | numbers.json: GphiStiffChangePct | auto |
| 24288 | G at φ = 4 % under D5 (MPa) | numbers.json: GphiGFour | auto |
| 281.5 | elastic bracket reaction at 2 mm (kN) | numbers.json: BrElasticFinalkN | auto |
| 220.5 | EP bracket reaction at 2 mm (kN) | numbers.json: BrEpFinalkN | auto |
| 100.5 | JC-PINN bracket peak (kN) | numbers.json: BrUsermatPeakkN | auto |
| 1.150 | UY at the peak (mm) | numbers.json: BrUsermatPeakU | auto |
| 86.3 | JC-PINN reaction at 2 mm (kN) | numbers.json: BrUsermatFinalkN | auto |
| 136.0 | largest element von Mises, JC-PINN bracket (MPa) | numbers.json: BrUsermatPeakStress | auto |
| 140.8 | elastic and EP initial stiffness (kN/mm) | numbers.json: BrElasticStiff | auto |
| 120.0 | JC-PINN initial stiffness (kN/mm) | numbers.json: BrUsermatStiff | auto |
| 0.852 | stiffness ratio | numbers.json: BrStiffRatio | auto |
| 102 | flagged elements at 2 mm, 5 mm mesh | numbers.json: BrUsermatFlagged | auto |
| 690 | elastic max element von Mises at 2 mm (MPa) | numbers.json: BrElasticFinalStress | auto |
| 321 | EP max element von Mises at 2 mm (MPa) | numbers.json: BrEpFinalStress | auto |
| 0.012 | EP max plastic strain at 2 mm | numbers.json: BrEpEqps | auto |
| 7,304 | elements, 5 mm mesh | numbers.json: MeshElemCoarse | auto |
| 58,432 | elements, 2.5 mm mesh | numbers.json: MeshElemFine | auto |
| −9.8 | peak change on halving the elements (%) | numbers.json: BrMeshPeakChangePct | auto |
| 90.6 | peak on the 2.5 mm mesh (kN) | numbers.json: MeshPeakFinekN | auto |
| 0.845 | UY at the 2.5 mm peak (mm) | numbers.json: MeshPeakFineU | auto |
| −0.11 | stiffness change on halving (%) | numbers.json: MeshStiffChangePct | auto |
| −10.3 | force at 2 mm change on halving (%) | numbers.json: MeshFinalChangePct | auto |
| −19.2 | force at 1.150 mm change on halving (%) | numbers.json: MeshForceMidChangePct | auto |
| 0.12 | max element EQPS, 5 mm | numbers.json: MeshEqpsCoarse | auto |
| 0.32 | max element EQPS, 2.5 mm | numbers.json: MeshEqpsFine | auto |
| 0.7 | largest EP force change on halving (%) | numbers.json: MeshEpMaxChangePct | auto |
| 93 | lower share of the force change due to softening (%) | numbers.json: MeshSofteningShareMin | auto |
| 98 | upper share (%) | numbers.json: MeshSofteningShareMax | auto |
| 2.66 | growth of max EQPS on halving, USERMAT | numbers.json: MeshUmStrainRatio | auto |
| 648 | flagged elements at 2 mm, 2.5 mm mesh | numbers.json: MeshFlagFine | auto |
| 2e-15 | Fortran vs Python flow stress | numbers.json: VerStressErr | auto |
| 3e-9 | analytic slope vs finite differences | numbers.json: VerSlopeErr | auto |
| 1e-10 | consistent tangent vs finite differences | numbers.json: VerTangentErr | auto |
| 1e-12 | increment-size spread (MPa) | numbers.json: VerIncSpread | auto |
| 5 | range-flag checks | numbers.json: VerFlagChecks | auto |
| 2,000 | offline check points | numbers.json: VerFlowPoints | auto |
| 1.2e-5 | MAPDL single element vs offline (MPa) | numbers.json: SeMaxDiff | auto |
| 240 | substeps in the single-element test | numbers.json: SePoints | auto |
| 75.41 | final single-element stress (MPa) | numbers.json: SeSFinal | auto |
| 0.1188 | final single-element EQPS | numbers.json: SeEqpsFinal | auto |
| 3.4e-13 | NumPy vs PyTorch reproduction (MPa) | numbers.json: NumpyTorchErr | auto |
| 35.9 | limit load (kN) | numbers.json: ClLimitkN | auto |
| 35.92 | first-yield load, unrounded (kN) | numbers.json: ClFirstYieldkN | auto |
| 136.06 | flow stress at first yield, study point (MPa) | numbers.json: ClStudyFlowStress | auto |
| 3.788 | fillet von Mises per kN (MPa/kN) | numbers.json: ClFilletVM | auto |
| 58.3 | peak/(1.5 × 1.15) bound (kN) | numbers.json: ClCapabilitykN | auto |
| 41.3 | limit × 1.15 (kN) | numbers.json: ClLimitFFkN | auto |
| 36 | K_mat, low (MPa√m) | numbers.json: ClKmatLow | auto |
| 40 | K_mat, middle (MPa√m) | numbers.json: ClKmatMid | auto |
| 50 | K_mat, high (MPa√m) | numbers.json: ClKmatHigh | auto |
| 30 | longest crack modelled (mm) | numbers.json: ClCrackMax | auto |
| 39 | crack line leaves the section (mm) | numbers.json: ClCrackExit | auto |
| 0.5774 | k(30 mm) (MPa√m per kN) | numbers.json: ClWeakk | auto |
| 49.96 | collapse load, weakest case (kN) | numbers.json: ClWeakPC | auto |
| 0.462 | μ, weakest case | numbers.json: ClWeakMu | auto |
| 20.73 | K_I at the limit load, weakest case (MPa√m) | numbers.json: ClWeakKILim | auto |
| 0.576 | K_r at the limit load | numbers.json: ClWeakKrLim | auto |
| 0.719 | L_r at the limit load | numbers.json: ClWeakLrLim | auto |
| 0.853 | f(L_r) at the limit load | numbers.json: ClWeakfLim | auto |
| 44.80 | residual strength, weakest case (kN) | numbers.json: ClWeakPfkN | auto |
| 1.248 | lowest reserve factor | numbers.json: ClMinRF | auto |
| 44.36 | residual strength, second peak (kN) | numbers.json: ClWeakPfSecondkN | auto |
| 1.236 | reserve factor, second peak | numbers.json: ClMinRFSecond | auto |
| 0.718 | K_r = f at failure | numbers.json: ClWeakKrFail | auto |
| 0.897 | L_r at failure | numbers.json: ClWeakLrFail | auto |
| 28.5 | first yield on the 2.5 mm mesh (kN) | numbers.json: ClFirstYieldFinekN | auto |
| −12.4 | 2D vs 3D peak (%) | numbers.json: ClTwoDPeakPct | auto |
| −5.0 | 2D vs 3D fillet S1 per kN (%) | numbers.json: ClTwoDSOnePct | auto |
| +9.6 | 2D vs 3D elastic stiffness (%) | numbers.json: ClTwoDStiffPct | auto |
| 5.2 | K_I scaling for the 2D/3D check (%) | numbers.json: ClKScalePct | auto |
| 43.3 | weakest case with scaled K_I (kN) | numbers.json: ClKScaledWeakkN | auto |
| 23.4 | CL at K = 20 MPa√m, low (mm) | numbers.json: ClLowKMin | auto |
| 23.5 | CL at K = 20 MPa√m, high (mm) | numbers.json: ClLowKMax | auto |
| −2.3 | limit-load drop, φ 0 → 7.85 % (%) | numbers.json: ClLimitDropPct | auto |
| 36.25 | limit load at φ = 0 (kN) | numbers.json: ClLimitPhiZerokN | auto |
| 35.43 | limit load at φ = 7.85 % (kN) | numbers.json: ClLimitPhiMaxkN | auto |
| −2.0 | residual-strength drop at 30 mm (%) | numbers.json: ClPfLongDropPct | auto |
| 3 | Irwin plastic zone, low (mm) | numbers.json: ClPlasticZoneMin | auto |
| 31 | Irwin plastic zone, high (mm) | numbers.json: ClPlasticZoneMax | auto |
| 134.20 | first-yield flow stress at φ = 7.85 % (MPa) | numbers.json: ClFlowStressPhiMax | auto |
| 0.84 | per-curve A − Bεⁿ floor, mean (MPa) | numbers.json: FloorJCMean | auto |
| 0.30 | per-curve cubic, mean (MPa) | numbers.json: FloorCubicMean | auto |
| 2.878 | wider 32–32 network, case CV (MPa) | numbers.json: ScrWide | auto |

### From `sensitivity_study_point.json` (this folder; prediction only)

| Value | Meaning | Source | Check |
|---|---|---|---|
| −44.58 | strain 0.0002 → 0.0999 along the study-point curve (%; quoted −44.6) | sensitivity: one_at_a_time.strain.change_along_curve_pct | auto |
| −31.28 | temperature 30 → 200 °C, curve mean (%; quoted −31.3) | sensitivity: one_at_a_time.T.change_of_curve_mean_pct | auto |
| −13.7 | temperature, at the first strain (%) | sensitivity: one_at_a_time.T.change_at_0.0002_pct | auto |
| −72.76 | temperature, at the last strain (%; quoted −72.8) | sensitivity: one_at_a_time.T.change_at_0.0999_pct | auto |
| 25.36 | rate 10⁻⁵ → 10⁻³, at the first strain (%; quoted 25.4) | sensitivity: one_at_a_time.rate.change_at_0.0002_pct | auto |
| −15.85 | rate, at the last strain (%; quoted −15.9) | sensitivity: one_at_a_time.rate.change_at_0.0999_pct | auto |
| 9.17 | rate, curve mean (%; quoted 9.2) | sensitivity: one_at_a_time.rate.change_of_curve_mean_pct | auto |
| 4.38 | G over its range, curve mean (%; quoted 4.4) | sensitivity: one_at_a_time.G.change_of_curve_mean_pct | auto |
| 0.23 | density over its range, curve mean (%) | sensitivity: one_at_a_time.rho.change_of_curve_mean_pct | auto |
| −1087.4 | H at ε̄_p = 0.0002 (MPa; quoted −1,087) | sensitivity: slope.points.0.H_MPa | auto |
| −578.5 | H at ε̄_p = 0.05 (MPa) | sensitivity: slope.points.2.H_MPa | auto |
| −443.4 | H at ε̄_p = 0.0999 (MPa; quoted −443) | sensitivity: slope.points.4.H_MPa | auto |
| −1105.8 | Et at ε̄_p = 0.0002 (MPa; quoted −1,106) | sensitivity: slope.points.0.E_t_MPa | auto |
| −583.7 | Et at ε̄_p = 0.05 (MPa) | sensitivity: slope.points.2.E_t_MPa | auto |
| −608.3 | mean slope over the curve (MPa; quoted −608) | sensitivity: slope.mean_slope_0.0002_to_0.0999_MPa | auto |
| 65279.1 | E = 2G(1 + ν) at the study point (MPa; quoted 65,279) | sensitivity: study_point.E_MPa | auto |
| 73623.0 | 3G at the study point (MPa; quoted 73,623) | sensitivity: study_point.three_G_MPa | auto |

### Recomputed from the locked model or by arithmetic (`scripts/check_endsem_pack.py`)

| Value | Meaning | Source | Check |
|---|---|---|---|
| 98.71 | Equation 1 alone, study point, ε = 0.05 (MPa) | recomputed: eq1_study_005 | auto |
| 99.39 | JC-PINN, study point, ε = 0.05 (MPa) | recomputed: pinn_study_005 | auto |
| 148.31 | Equation 1 alone at the reference condition, ε = 0.0002 (MPa) | recomputed: eq1_ref_start | auto |
| 0.476 | Equation 1 end/start ratio (every condition) | recomputed: eq1_shape_ratio | auto |
| 139.9 | Equation 1 alone, study point, ε = 0.0002 (MPa) | recomputed: eq1_study_start | auto |
| 67.60 | JC-PINN, 300 °C, 10⁻⁴ s⁻¹, φ = 4 %, first strain (MPa) | recomputed: pinn_300_start | auto |
| 4.28 | the same, last strain (MPa) | recomputed: pinn_300_end | auto |
| 108.03 | JC-PINN, 200 °C, 10⁻⁵ s⁻¹, φ = 4 %, first strain (MPa) | recomputed: pinn_200slow_start | auto |
| 6.13 | the same, last strain (MPa) | recomputed: pinn_200slow_end | auto |
| 1,960 | numbers in the five-member model | recomputed: total_params | auto |
| 23,463 | Hashin–Shtrikman G at φ = 4 % (MPa) | recomputed: g_hs_4 | auto |
| 23,399 | Mackenzie G at φ = 4 % (MPa) | recomputed: g_mack_4 | auto |
| 21,569 | Mackenzie G at φ = 7.85 % (MPa) | recomputed: g_mack_785 | auto |
| 22.0 | LEFM a_c illustration (mm) | recomputed: a_c_illus | auto |
| 13.8 | Irwin zone illustration (mm) | recomputed: r_p_illus | auto |
| 66.4 | first-yield load with the EP yield (kN, illustration) | recomputed: ep_first_yield | auto |
| 6.2e9 | elements to mesh 50 µm pores (illustration) | recomputed: n_elem_pores | auto |

### From saved CSV files (`scripts/check_endsem_pack.py`)

| Value | Meaning | Source | Check |
|---|---|---|---|
| 1.55 | first UY with a flagged element, 5 mm mesh (mm) | csv: first_flag_5mm | auto |
| 14 | elements flagged at that step | csv: first_flag_5mm_count | auto |
| 1.044 | first UY with a flagged element, 2.5 mm mesh (mm) | csv: first_flag_2p5mm | auto |
| 112 | elements flagged at that step | csv: first_flag_2p5mm_count | auto |

### Read by hand from other files and from the report

| Value | Meaning | Source | Check |
|---|---|---|---|
| 11.8 / 1.7 / 39.7 MPa | Equation 1 misfit for cases 2, 46, 60 | report p. 13, Figure 5 | read |
| 0.71 / 0.20 / 0.06 | end/start stress at 30 °C 10⁻⁵, 200 °C 10⁻⁴, case 60 | report p. 14 | read |
| 0.49 | end/start stress at 30 °C, 10⁻³ s⁻¹ | complete-study-guide.md §7 | read |
| 4.24 / 4.42 / 2.010 | frozen score; weakest trend penalty score and its CV | report p. 14 | read |
| 2,579 | checked points in 30–200 °C | report p. 19 | read |
| 10.01 % | temperature 30 → 100 °C effect | report p. 19, Figure 12 | read |
| 7.78 × 10⁵ mm³ | bracket volume | report p. 11 | read |
| 231.5 × 230 × 40 mm | bracket size | report pp. 3, 11 | read |
| 1.48 to 136.06 MPa | Figure 15 legend range (legend: 1.47717 to 136.056) | report p. 21, Figure 15 | read |
| 136.1 MPa | Figure 15 maximum as rounded in the text | report p. 21 | read |
| 0.4350 / 0.4386 MPa | Windows/Python 3.14 retrain vs locked run (report only) | report p. 26 | read |
| 0.27 % | initial flow-stress difference, G = 24541 vs 24288 | report p. 26 | read |
| 40–60; 35.9, 40.5, 49.8; 20–30 MPa√m | literature K_IC (Hitzler; AlRedha; Paul) | report p. 24 | read |
| 4.14 MPa/kN | R10 fillet S1 per kN (elastic) | `bracket/ansys_usermat/zones_uy_2026-11-18/README.md` | read |
| UY = 0.55 mm | first plastic strain at the fillet | `zones_uy_2026-11-18/README.md` | read |
| 0.186 | upper-bore plastic strain at 2 mm | `zones_uy_2026-11-18/README.md` | read |
| 3.711 MPa/kN; +26 % | support-corner value; 2.5 mm rise of the peak nodal stress per kN | `docs/proposals/limit-load-check-2026-11-20.md` | read |
| 64 | wedge (prism) elements in the 5 mm mesh | `bracket/ansys_usermat/mesh_2026-11-17/README.md` | read |
| 34,763 | nodes, 5 mm mesh | `bracket/ansys_usermat/mesh_uy_2026-11-18/README.md` | read |
| 119.95 / 119.82 kN/mm | stiffness, 5 and 2.5 mm meshes | `mesh_uy_2026-11-18/README.md` | read |
| 81.2 / 77.4 kN | 2.5 mm forces at 1.150 mm and 2 mm | `mesh_ep_uy_2026-11-18/README.md`, `mesh_uy_2026-11-18/README.md` | read |
| 46 s / 3,635 s | wall time, 5 and 2.5 mm USERMAT runs | `mesh_uy_2026-11-18/README.md` | read |
| 76,600 MPa; 251.45 → 524.3 MPa | Workbench EX; EP card yield and hardening | `bracket/ansys_usermat/results_2026-11-17/README.md` | read |
| 135.82 MPa | single-element peak at ε₁₁ = 0.0025 | `umat/ansys_test/results_2026-11-17/README.md` | read |
| 25.3 / 4.8 / 2.4 / 4.2 / 4.6 MPa | α development check (0.001 … 10) | `configs/jc_pinn.json` development notes | read |
| 27.376 MPa | training stress standard deviation s_y | `docs/spec.md` §6 | read |
| 0.00238–0.00243 / 0.00039–0.00041 | weight and data loss terms | `docs/spec.md` §6 | read |
| 0.171 → 0.0028 | member-0 training loss, first and last | `reports/jc_pinn_20261107/training_trace_member0.json` | read |
| 8.65 MPa | per-curve A − Bεⁿ floor, worst (case 60) | `reports/jc_pinn_20261107/improvement_screen.json` | read |
| 6.02 | extended-backbone score | `improvement_screen.json` | read |
| 17.1 MPa | hardest hidden group (case 60), JC-PINN | `reports/jc_pinn_20261107/README.md` | read |
| 0.504 MPa | pooled point RMSE on test | complete-study-guide.md §23 | read |
| 2.5 % | wrong density sign at 200–300 °C | `docs/spec.md` §8 | read |
| 22 / 17 / 3 / 0.2 MPa | one-level effect of T, rate, G, density in the data | complete-study-guide.md §7 (EDA slide notes) | read |
| 2.150 / 4.072 | longer training; weaker weight decay (case CV, MPa) | report p. 20 | read |
