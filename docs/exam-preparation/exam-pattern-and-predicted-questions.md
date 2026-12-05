# End-semester exam: question pattern and predicted questions

**Team 8 · ME5127 Multiscale Modelling of Materials using ML · prepared 2 December 2026**

This pack is built from the sample paper (ME5127, 3 December 2024, 50 points, 24 pages, read in full) and from our own project files. It has four parts:

1. how the paper is built and what the examiner asks, team by team (Section 1);
2. the questions we are most likely to get on our project, with model answers (Sections 2–4);
3. the LOCA case study: which passages answer which question, with model answers (Section 5);
4. a template for an unseen case study, and exam-day tactics (Sections 6–7).

Every project number here is from `report/numbers.json`, the locked run or the bracket/crack result folders. Background theory is marked as such.

---

## 1. How the paper is built

| | Part A: case study | Part B: term-project exam |
|---|---|---|
| Points | 25 | 25 |
| Time | 2 hours | 1 hour |
| Content | 10 "topics" of extracts from papers, theses and reports, with figures and data, then **5 questions × 5 points** | A separate sheet per team: **Q1–Q4 × 4 points, Q5 × 9 points**, built from the team's own report |
| Instruction | "Answer the questions with proper supporting evidence or logical reasoning" | Questions quote the report's equations, statements and figures |

(The sheets are headed "Mid-Semester Examination" but are dated 3 December 2024, the end-semester exam.)

**Time budget.** Part A: read the case study once (about 20 min), then about 20 min per question. Part B: about 8 min per 4-point question and about 25 min for the 9-point question.

### 1.1 The Part B trend: what every team was asked

Ten team sheets are in the sample (Teams 1–7, 9, 11, 12). Grouping their 50 questions:

| Question family | Typical wording | Teams (of 10) |
|---|---|---|
| **User-material code** (the paper says "UMAT") | "What is **Et** in the UMAT code? How is it calculated and where is it used in the FE numerical scheme?" (4 teams) · "What is the **(material) Jacobian matrix** for plasticity? How is it calculated and where is it used?" (3) · "How is the **ML-derived constitutive law incorporated into the UMAT** code? Explain with a **flow-chart**" (3) | **10 of 10** |
| **Heterogeneous microstructure in FEM** | "How is the heterogeneous microstructure accounted for within the FEM simulation?" | **7 of 10** |
| **Mesh size and type** | 9-point: "Explain the effect of mesh size and type on the sensitivity of [grain size / dislocation density] and strain-rate on the observed plastic deformation" (4 teams) · 4-point: explain the report's tetrahedral-mesh statement (2 teams) | **6 of 10** |
| **Critical reading of the team's own result** (mostly the 9-point question) | discrepancy with the literature (failure should be in the heat-affected zone, the FE shows uniform stress) · a counter-intuitive trend that "violates Hall–Petch" · "explain the x- and y-values; is it reasonable?" (a stress of 10⁻¹⁵) · "why not nano-size grains?" · "explain the plots and key findings" · "summarise the effect of strain-rate and dislocation density" | **6 of 10** |
| **Constitutive equation** | "Write and describe the Johnson–Cook model" · "explain the following equation (from the report)" · "state the underlying reason for the selected constitutive law" · "compare Hall–Petch / Taylor's equation with the ML-derived equation" · "why JC instead of a regular polynomial?" · "minimum polynomial degree to capture plasticity" | **5 of 10** |
| **"Explain the following statement (taken from the report)"** | a sentence quoted from the report | **5 of 10** |
| **Rank the inputs by sensitivity** | "Rank strain, strain-rate and grain size (or dislocation density) by sensitivity on plastic deformation, with reasoning" | **4 of 10** |
| **Physics of the team's microstructure variable** | role of dislocation density · grain size and toughness · effect of grain size on plasticity · "is the temperature variation included?" | **4 of 10** |
| **Consistency of an input with the ML equation** | "Chosen yield strength in the report is 300 MPa. Is this value compatible with the ML-based equation? If not, explain its effect on the FEM results" | 2 of 10 |
| **Alternative ML model** | "Suggest an alternative ML model or approach to develop a microstructure-sensitive constitutive law" | 2 of 10 |
| **Modelling choice** | "Was geometrical symmetry applied? If not, why?" | 1 of 10 |

### 1.2 What this tells us

1. **Every team got a user-material question.** Expect one of: the tangent modulus Et (our H), the material Jacobian (our consistent tangent), or a flowchart of how the ML law sits inside the user material. Learn all three (Section 2). **Note on names:** the paper says "UMAT" because the 2024 teams used **Abaqus**, where the user-material subroutine is called UMAT. We used **ANSYS**, where it is called **USERMAT** (`usermat3d`). Answer in USERMAT terms, and say so in your first line (see the comparison box in Section 2A).
2. **"Heterogeneous microstructure in FEM" was asked to 7 of 10 teams.** Our microstructure variable is **porosity**. Be ready to say honestly how porosity enters our FE model and what is missing (Section 2, B1).
3. **The 9-point question attacks the weakest or most surprising result in the report**: a discrepancy with the literature, a counter-intuitive trend, an unphysical number, or mesh effects. For us the obvious targets are: the tiny density-only porosity effect (−0.17 %), the softening and its mesh dependence (−9.8 %), the control beating the JC-PINN, the CL > 30 mm bound, the 690 MPa elastic stress, and the EP card that does not match the model (Section 3).
4. **Questions substitute the team's own variables.** Where other teams had "grain size" or "dislocation density", we will have **porosity / density**, **shear modulus G** and **temperature**.
5. **The examiner reads the report closely**: equations and sentences are quoted verbatim, and inputs are cross-checked (the 300 MPa yield question). Know our report's key sentences (Section 4) and our numbers (key-number table in the study guide).
6. **The examiner's own work** (the Topic-10 source in Part A) is physics-based thermal-creep modelling with multiscale FE. Answers that name **length scales, physical mechanisms, governing equations, boundary conditions and verification** score well.

---

## 2. Predicted 4-point questions, with model answers

**How to write a 4-point answer:** the definition, the equation, our numbers, then one sentence on the limitation. Use 6–10 lines, plus a sketch where one helps. The ★ marks show how likely each question is, judged from the Part B trend.

### A. User-material code (every team got one)

> **"UMAT" in the question, "USERMAT" in our project.** Both are user-material subroutines that the FE solver calls at every integration point and iteration: they receive the stress, the state variables and the strain increment, and return the updated stress, the **material Jacobian** and the updated state variables. Abaqus calls it **UMAT**; ANSYS calls it **USERMAT**. Ours is the ANSYS one (`umat/jc_pinn_usermat3d.F`, subroutine `usermat3d`); **there is no Abaqus UMAT in our project.** If the exam says "UMAT", open with: *"In our project the user material is an ANSYS USERMAT, the ANSYS equivalent of an Abaqus UMAT."*
>
> | | Abaqus UMAT | ANSYS USERMAT (ours) |
> |---|---|---|
> | Subroutine | `UMAT(...)` | `usermat3d(...)`, called through ANSYS's `usermat.F` (3D, plane strain, axisymmetric) |
> | Stress in/out | `STRESS` | `stress` |
> | Strain increment | `DSTRAN` | `dStrain` |
> | **Material Jacobian** (consistent tangent) | `DDSDDE` | **`dsdePl`** |
> | State variables | `STATEV` (declared with `*DEPVAR`) | `ustatev` (declared with `TB,STATE`) |
> | Material constants | `PROPS` (`*USER MATERIAL, CONSTANTS=`) | `prop` (`TB,USER` + `TBDATA`) |
> | Ask the solver to cut the increment | set `PNEWDT` < 1 | set **`keycut = 1`** |
> | Order of the 3D components | 11, 22, 33, 12, **13, 23** | 11, 22, 33, 12, **23, 13** |
> | Shear strain | engineering (γ = 2ε) | engineering |
> | Energies, plastic strain | `SSE`, `SPD`; plastic strain via `STATEV` | `sedEl`, `sedPl`; `epsPl`, `epseq` |
> | Build | `abaqus job=… user=umat.f` | `ANSUSERSHARED` → `usermatLib.dll`, found through `ANS_USER_PATH` |
>
> (Inside our core routine `JCPRM` the tangent array is named `DDSDDE`, a common name for the material Jacobian; the wrapper returns it to ANSYS as `dsdePl`.)

#### A1 ★★★ What is the material Jacobian (consistent tangent) in your USERMAT? How is it calculated and where is it used in the FE numerical scheme?

- **What it is.** The material Jacobian is the derivative of the updated stress with respect to the strain increment at one integration point, $\mathbf C=\partial\Delta\boldsymbol\sigma/\partial\Delta\boldsymbol\varepsilon$: a 6×6 matrix in ANSYS order 11, 22, 33, 12, 23, 13. Our routine returns it as `dsdePl` (built as `DDSDDE` in `JCPRM`).
- **How it is calculated.**
  - *Elastic step:* $\mathbf C^e=\lambda_L\,\mathbf I\otimes\mathbf I+2G\,\mathbb I$, with G from the input and ν = 0.33 (assumed), so E = 2G(1 + ν) = 65,279 MPa at the study point.
  - *Plastic step:* the **consistent (algorithmic) tangent** of the radial return:
$$
\mathbf C^{alg}=K\,\mathbf I\otimes\mathbf I+2G\theta\,\mathbb I_{dev}+\left(\frac{3GH}{3G+H}-3G\theta\right)\mathbf f\otimes\mathbf f,\qquad \theta=\frac{\sigma_y}{q^{tr}},\ \mathbf f=\frac{\mathbf s^{tr}}{q^{tr}}
$$
    Here H = dσ_y/dε̄_p is the analytic slope of the JC-PINN flow stress (A2).
- **Where it is used.** In ANSYS's **global Newton–Raphson** iteration: $\mathbf K_t=\sum_e\int\mathbf B^{\top}\mathbf C\,\mathbf B\,dV$, then $\mathbf K_t\Delta\mathbf u=\mathbf R$. A consistent tangent gives quadratic convergence. A wrong tangent slows or breaks convergence, but does not change a converged answer.
- **Verified:** it matches finite differences to 10⁻¹⁰. With softening (H < 0) the tangent loses stiffness in the flow direction, which is the root of localisation.

#### A2 ★★★ What is Et in your user-material (USERMAT) code? How is it calculated and where is it used?

- **Et is the tangent modulus:** the slope of the uniaxial stress–total strain curve in the plastic range, $E_t=d\sigma/d\varepsilon$.
- **Link to the plastic modulus H** (the slope against plastic strain), which is what our code uses (variable `HARD`):
$$
E_t=\frac{E\,H}{E+H},\qquad H=\frac{E\,E_t}{E-E_t}
$$

- **How H is calculated in our USERMAT:** **analytically**, by the chain rule through Equation 1 and both tanh layers of each of the five networks:
$$
H=\hat\sigma\cdot\frac15\sum_{k=1}^{5}\left[\frac{-nB\,p^{\,n-1}}{A-Bp^{\,n}}+\frac{d\delta_k}{dp}\right]
$$
  H is set to 0 outside the data range (p < 0.0002 or p > 0.0999, where the flow stress is held flat). It agrees with finite differences to 3 × 10⁻⁹.
- **Where it is used:**
  1. in the **local Newton solve** of the return mapping, Δp ← Δp + g/(3G + H);
  2. in the **consistent tangent** term 3GH/(3G + H), and from there in the global stiffness.
- **Our value is negative (softening).** At the study point the average slope is (75.41 − 136.06)/(0.0999 − 0.0002) ≈ **−608 MPa**, so E_t ≈ −614 MPa. Because 3G ≈ 73,600 MPa ≫ |H|, the local solve stays well posed, but the global problem localises (mesh dependence).

#### A3 ★★★ How is the ML-derived constitutive law incorporated into the user-material (USERMAT) code? Explain with a flowchart.

```text
equation.json  (locked: 5 members x [7 Eq.1 constants + 385 weights], scalers)
   |  scripts/write_umat.py fills Fortran templates (weights as DATA; no refit)
   v
umat/jc_pinn_usermat3d.F   offline check vs Python: stress 2e-15, tangent 1e-10
   |  compile with ANSYS UPF (ifx + VS 2019) -> usermatLib.dll; ANS_USER_PATH
   v
APDL / Workbench snippet:
   TB,USER  (T, rate, rho, G, nu, ITEMP, G_el)      TB,STATE (4 variables)
   v
ANSYS: every substep -> every Newton iteration -> every integration point
       calls usermat3d(sigma_n, d_eps, state):
  1. elastic trial    s_tr = s_n + Ce:d_eps ,  q_tr = sqrt(3/2 s:s)
  2. JCPFLW  range flags (1: ep>0.0999, 2: T<30 or >300 C, or
             rate/rho/G outside data, 4: 200<T<=300 C);
             hold ep in [0.0002, 0.0999]
  3. JCPSIG  for k = 1..5:  sJC_k = Eq.1(theta_k),  d_k = 5-16-16-1 net
             sy = exp(mean_k[ln sJC_k + d_k]);  H = d sy/d ep (analytic)
  4. q_tr <= sy ?  yes -> elastic: return s_tr and Ce
                   no  -> solve q_tr - 3G dp - sy(p+dp) = 0
                          (safeguarded Newton, denominator 3G + H)
                          not converged -> keycut = 1 (ANSYS bisects)
  5. update  s = (sy/q_tr) s_tr, hydrostatic part unchanged; ep, EQPS, SVAR1-4
  6. consistent tangent Calg  -> returned to ANSYS
   v
ANSYS assembles Kt and the residual, iterates to equilibrium, next substep
```

**Verification:** one SOLID185 element pulled to ε₁₁ = 0.12 in MAPDL 2024 R1 matched the offline result to **1.2 × 10⁻⁵ MPa** at all 240 substeps (final σ₁₁ = 75.41 MPa, EQPS 0.1188, flag 1).

### B. Microstructure in the FE model (asked to 7 of 10 teams)

#### B1 ★★★ How is the heterogeneous microstructure (porosity) accounted for within your FEM simulation?

**Honest answer: as a homogenised (smeared) property, not as explicit pores.**

- Each FE run has **one uniform porosity**, given through the USERMAT inputs:
  - density ρ, with φ = 1 − ρ/2700: this changes the **flow stress** through the JC-PINN (in the data, −0.34 % over φ 0 → 7.85 %);
  - shear modulus G: this changes the **elastic stiffness** and is also a model input. In the coupled study, G = 25300(1 − φ) (decision D5): stiffness −7.85 %, peak −3.38 %.
- **Not represented:** the pores' size, shape, orientation, location and clustering; the stress concentration around a pore (about 2 for a spherical pore); void growth and coalescence; pressure-sensitive yielding (J2 is pressure-insensitive); and through-thickness or build-direction gradients of porosity.
- **The one explicit defect** is the crack in the critical-flaw-length (CL) study: a through-thickness edge crack at the R10 fillet, a = 1–30 mm, modelled explicitly in 2D.
- **How to do better:**
  1. map CT-measured porosity onto elements (element groups with their own ρ and G);
  2. model explicit pores in a representative volume element (RVE), homogenise, and train an ML surrogate on the results;
  3. use **Gurson–Tvergaard–Needleman** porous plasticity, $\Phi=\left(\frac{\sigma_{eq}}{\sigma_y}\right)^2+2q_1f\cosh\left(\frac{3q_2\sigma_m}{2\sigma_y}\right)-(1+q_3f^2)=0$, with the void fraction f evolving;
  4. use random porosity fields with Monte Carlo runs for scatter.

### C. The constitutive law (5 of 10 teams)

#### C1 ★★★ Write and describe the Johnson–Cook model. How does your Equation 1 differ?

**Classic JC (Background):**
$$
\sigma_y=(A+B\varepsilon_p^{\,n})(1+C\ln\dot\varepsilon^*)(1-T^{*m}),\qquad \dot\varepsilon^*=\dot\varepsilon/\dot\varepsilon_0,\quad T^*=\frac{T-T_r}{T_m-T_r}
$$
The three factors are strain hardening (A = yield stress, B and n hardening), strain-rate hardening (C) and thermal softening (m). The model is separable, has few constants, and is built into FE codes.

**Our Equation 1:**
$$
\sigma_{JC}=[A-B\varepsilon^n][1+C\ln\dot\varepsilon^*][1-T^{*m}][G/G_0]^q[1-\phi]^r
$$
with ε̇₀ = 10⁻⁵ s⁻¹, T_r = 30 °C, T_M = 600 °C, G₀ = 25300 MPa and φ = 1 − ρ/2700.

**The differences:**

- a **minus sign**, because all 73 histories soften;
- a **G factor** and a **porosity factor**;
- ε is the **total** strain E11, not plastic strain;
- bounds: B = Aβ/0.1ⁿ with β ≤ 0.99, so the strain term stays ≥ 0.01A > 0; C, q, r ≥ 0. Without the bound, r came out as −0.027.

**Calibrated constants:** A 148.77 MPa, B 526.23 MPa, n 0.828, C 0.0292, m 1.113, q 0.717, r 0.

#### C2 ★★ Why was a JC-type law chosen for the ML part, instead of a regular polynomial equation?

- **JC:**
  - every factor has a physical meaning and a sign we can enforce, so the trends are correct and the stress stays positive;
  - it has only 7 constants, extrapolates in a bounded way, and is standard in FE codes;
  - it gives the network a physical starting point: with a zero-initialised correction, the untrained model *is* Equation 1.
- **A polynomial** in (ε, ε̇, ρ, G, T) with cross terms:
  - its coefficients have no physical meaning;
  - it is ill-conditioned when the inputs differ by many orders of magnitude (rate ~10⁻⁵ against density ~2700), which gives huge coefficients;
  - it diverges outside the data, so it can predict negative stress or wrong trends;
  - its fitted "yield stress" need not match the material.
- **Our evidence:**
  - A − Bεⁿ fitted to each curve separately leaves 0.84 MPa; a cubic per curve reaches 0.30 MPa. But that is 4 constants per curve, with no condition dependence.
  - Equation 1 alone is too rigid (7.37 MPa), which is why a neural correction multiplies it (0.439 MPa).
- **Honest caveat:** the control without Equation 1 was more accurate (0.338 MPa), so the JC form buys interpretability, not accuracy.

#### C3 ★★ Explain the equation σ̂ = σ_JC(θ)·exp(δ) (taken from the report).

- **σ_JC** is Equation 1, the physical backbone.
- **δ** is a 5–16–16–1 tanh network with inputs (T, log₁₀ ε̇, ρ, G, E11), standardised; it has 385 weights.
- **exp(δ)** is a multiplicative correction *factor*: exp(δ) = 0.9 means 10 % below Equation 1. It keeps the stress positive, and in log space ln σ̂ = ln σ_JC + δ, so Equation 1's factors add.
- **The output layer starts at zero**, so δ = 0 and the untrained model *is* Equation 1.
- **The final model averages five copies** (seeds 0–4) by geometric mean: σ̂ = exp(mean_k ln σ̂_k). That gives 1,960 parameters in total.
- **The correction is large in practice:** mean |δ| on the test set is 0.47. At the study point, at large strain, exp(δ) ≈ 1.9.

#### C4 ★★ Compare the classic Johnson–Cook equation with your fitted equation. Give reasons for the differences.

- **A − Bεⁿ instead of A + Bεⁿ.** The data soften, so stress falls with strain. n = 0.83 < 1 makes the drop steepest at small strain.
- **C = 0.029 > 0** (positive rate sensitivity at the start of the curves). But the data show the rate effect *reversing* at large strain (the curves cross near 6 % strain at 30 °C), which a separable law cannot represent.
- **m = 1.11:** nearly linear thermal softening in T*.
- **q = 0.72:** stress grows with G. This is consistent with flow stress scaling with the shear modulus, as in Taylor hardening τ = αGb√ρ_d (Background; ρ_d here is dislocation density).
- **r = 0:** the porosity effect (0.3 MPa) is too small to resolve under Equation 1's roughly 10 MPa misfit. The data imply r ≈ 0.041, and the network carries the effect instead.
- **The constants inside the JC-PINN differ** (A = 87.7 against 148.8). With joint training and λ = 0, the backbone and the correction are not separately identifiable, so quote the calibrated set.

### D. Rank the inputs (4 of 10 teams)

#### D1 ★★★ Rank strain, strain rate, temperature, shear modulus and density (porosity) by their effect on the plastic response, with reasons.

| Input | Evidence (simulated data, φ = 4 % study table and the pair analysis) | Rank |
|---|---|---|
| **Strain** | Stress falls by about 50 % over 0.0002 → 0.0999 (average 138 → 68 MPa; study point 136.06 → 75.41, −45 %) | 1 (along with T) |
| **Temperature** | One step ≈ 22 MPa; 30 → 100 °C: −10.0 %; 30 → 200 °C at 10⁻⁴: −14 % at the start but **−73 %** at 10 % strain (83.87 → 22.84 MPa) | 1–2 (dominant at large strain) |
| **Strain rate** | One decade ≈ 17 MPa; at 100 °C, 10⁻⁵ → 10⁻³: **+25 %** at the start, but **−16 %** at the end (curves cross) | 3 |
| **Shear modulus G** | Full range (−7.85 % in G): −5.45 % in stress; ≈ 3 MPa per step | 4 |
| **Density (porosity)** | φ 0 → 7.85 %: −0.34 % (≈ 0.3 MPa); ≈ 0.2 MPa per step; G acts **16×** more strongly (19× per % on the bracket) | 5 |

**Reasoning (Background).** Strain and temperature control softening: thermal activation and recovery make the curve fall much faster when hot. Rate sensitivity is moderate at these low rates. G sets the stress scale (as in the Taylor relation). Density changes little *in these simulations*, because density was varied independently of G.

**Caution:** in a real part, porosity also lowers G and creates flaws, so its practical importance is larger than rank 5 suggests.

### E. Consistency of inputs (2 of 10 teams)

#### E1 ★★ The elastic–plastic (EP) card in the report has yield 251 MPa and E = 76,600 MPa. Is this compatible with your ML equation? If not, what is the effect on the FEM results?

- **Not compatible.** At the study point (100 °C, 10⁻⁴ s⁻¹, φ = 4 %) the JC-PINN starts at **136.06 MPa** and softens to 75.41 MPa. Even the highest data condition starts at about 160 MPa (30 °C, 10⁻³). The USERMAT's E is 2G(1 + ν) = **65,279 MPa**, not 76,600.
- The EP card is the Workbench "AlSi10Mg – EP" material: multilinear hardening from 251.45 to 524.3 MPa at ε_p = 0.07, with **no recorded source**. It is a different material condition.
- **Effects on the bracket (5 mm mesh, UY = +2 mm):**
  - stiffness 140.8 (EP and elastic) against 120.0 kN/mm (USERMAT); the ratio 0.852 is exactly 65,279/76,600;
  - EP keeps hardening to 220.5 kN at 2 mm, while the JC-PINN peaks at 100.5 kN and softens to 86.3 kN;
  - maximum von Mises 321 against 136 MPa;
  - peak plastic strain at the R10 fillet (EP) against the loaded bore (JC-PINN); 0.012 against 0.12.
- **So the EP run is a reference only, not a validation.** A consistent comparison would need a hardening curve from the same material state as the data.

### F. Modelling choices and physics

#### F1 ★★ Is the temperature variation included in the FE calculation? If not, how did you study temperature?

- **No.** The bracket runs are **isothermal at 100 °C**. Temperature is a constant of the USERMAT (constant 1, with constant 6 = 0). There is no heat-transfer analysis and no thermal expansion, and the thermal tangent terms are zero. (The routine *can* read the analysis temperature through constant 6 = 1, but this was not used.)
- The strain rate is also a fixed constant (10⁻⁴ s⁻¹), not computed from Δε/Δt.
- **Temperature was studied at the material level:** the JC-PINN covers 30–200 °C, with test errors of 0.14–0.80 MPa across conditions. It is unvalidated between 200 and 300 °C (flag 4).
- **Effect:** at 10 % strain, 200 °C lowers the stress by about 73 % against 30 °C, so a hot bracket would be much weaker. That is a future FE study (a thermal step, then a structural step with ITEMP = 1).

#### F2 ★ Was geometrical symmetry applied? If not, why?

- **No.** The full 3D bracket was modelled (7,304 SOLID186 elements, 8 layers through the 40 mm thickness).
- **In plane, there is no symmetry:** two different arms, an offset bore, a single R10 crotch fillet, and the load (+P_y) on one half of the bore.
- **Through the thickness there is a mirror plane** at z = 20 mm, because the bracket is a straight extrusion and the supports, load and material are uniform through it. A half-thickness model with UZ = 0 on z = 20 mm would halve the problem; we kept the full model inherited from the team's Workbench mesh.
- **We did exploit the extrusion** for the crack: a **2D plane-strain** section. Its accuracy cost: stiffness +9.6 %, collapse load −12.4 % against 3D.

#### F3 ★★ What is the role of porosity on plastic deformation and fracture? (Use equations or a schematic.)

(Background, with our numbers.)

- **Less load-bearing area:** net-section stress ≈ σ/(1 − φ).
- **Lower stiffness:** G = G₀(1 − φ) (Voigt, upper bound; our D5) or G ≈ G₀(1 − 1.88φ) (dilute spherical pores, ν = 0.33).
- **Stress concentration** at each pore: about **2** for a spherical pore (Goodier: K_t = (27 − 15ν)/(2(7 − 5ν)) ≈ 2.06 at ν = 0.33), so plasticity starts locally at a lower load.
- **Void growth:** pores grow under tension and triaxiality (Rice–Tracey: dR/R ≈ 0.283 exp(1.5σ_m/σ_eq) dε_p), coalesce, and lower ductility. That is Gurson-type behaviour.
- **Fracture and fatigue:** a pore is a ready-made flaw. Irregular lack-of-fusion pores act like cracks and lower toughness and fatigue life.
- **In our project:** the density-only effect is −0.34 % in the data and −0.17 % on the bracket peak; with G coupled, −3.38 %. Effects 3–5 above are **not modelled** (a J2 homogenised material).

#### F4 ★ Explain the relationship between porosity and toughness. How did your CL study treat it?

- **Background:** pores ahead of a crack tip shorten the path to void coalescence, so toughness falls. LPBF AlSi10Mg is also anisotropic, because lack-of-fusion defects lie along layers. Literature K_IC: Hitzler et al. 40–60 MPa√m; AlRedha et al. 35.9/40.5/49.8 (K_Q values); Paul et al. about 20–30.
- **Our study (decision F1):** no K_IC(φ) relation was found, so K_mat = 36/40/50 MPa√m at **every** porosity. Porosity acts on CL only through stiffness and the collapse load (limit load −2.3 %, residual strength at 30 mm −2.0 %).
- **Sensitivity:** at K = 20 MPa√m, CL ≈ 23.4–23.5 mm at 35.9 kN. A measured K_IC(φ) is future work (Q5).

#### F5 ★★ Suggest an alternative ML model or approach to develop a porosity-sensitive constitutive law.

| Option | Why |
|---|---|
| Gaussian process regression | Smooth, gives uncertainty bands; good for 36 curves (we kept a GP as a reference in an earlier stage) |
| MLP predicting PCA coefficients of whole curves | Predicts the curve shape directly (tried earlier; rejected on condition holdouts) |
| Physics-embedded recurrent network (RNN/GRU with internal variables) | Needed if loading is non-monotonic (unloading, cycles), i.e. history dependence |
| RVE simulations with explicit pores (from CT) + homogenisation → NN surrogate | Puts real pore geometry into the law; the classic multiscale route |
| Gurson–Tvergaard–Needleman with NN-calibrated parameters | Pressure-sensitive porous plasticity with void evolution |
| CNN/GNN on CT images → effective properties | Uses the measured microstructure itself |
| Bayesian NN or deep ensemble | Uncertainty quantification for a safety-critical part |
| KAN or symbolic regression | Interpretable closed-form law |

#### F6 ★ Why SOLID186 hexahedra? Why not tetrahedra?

- **The mesh:** 7,304 quadratic SOLID186 elements (7,240 hexahedra, 64 wedges), swept in **8 layers** through the 40 mm thickness. The bracket is a straight extrusion, so it can be swept.
- **Quadratic (20-node):** captures the **bending** of the arm under +P_y and the curved R10 fillet and bore with fewer elements.
- **Hexahedra rather than tetrahedra:**
  - fewer elements for the same accuracy;
  - linear tetrahedra are too stiff (shear and volumetric locking), which is worse with nearly incompressible plastic flow;
  - quadratic tetrahedra (SOLID187) would be acceptable for a geometry that cannot be swept.
- **Other models:** the 2D crack model uses PLANE183 with **quarter-point singular elements** (KSCON) at the tip. The single-element test uses SOLID185, which is enough for a uniform stress state.

#### F7 ★ The elastic run gives 690 MPa at 2 mm. Is that reasonable?

- **Not physically.** A linear elastic material never yields, so stress grows in proportion to displacement (281.5 kN at 2 mm). 690 MPa exceeds any realistic AlSi10Mg strength.
- **The run is still useful, because it is linear:** stiffness 140.8 kN/mm, and stresses **per kN** that scale to any load below yield. Examples: fillet von Mises 3.788 MPa/kN and maximum principal stress S1 4.14 MPa/kN. These give the first-yield (limit) load 136.06/3.788 = 35.9 kN.
- **The team's explicit elastic run** peaked at 595.27 MPa at a **fixed corner**, a constraint singularity that keeps rising with mesh refinement, so it is not a real stress.

#### F8 ★ Explain the team's three explicit ANSYS runs (elastic, built-in JC, user-defined JC).

- Three Explicit Dynamics (AUTODYN) systems with the same STEP geometry and different material cards. At t = 0.06 s the peak von Mises stresses were:
  - elastic: **595.27 MPa** at a fixed corner (likely a singularity);
  - built-in JC: **320.79 MPa** near the bore;
  - user-defined JC table: **323.81 MPa** near the bore.
- Plasticity lowers the peak by about 46 % (a ratio of 1.86). The user-defined table differs from the built-in JC by 0.94 %: one number at one instant, which does not validate a material law.
- **Not verifiable:** the load history, mesh and energy balance were not archived. In an explicit solution of a quasi-static problem, the kinetic energy must stay small compared with the internal energy.
- **That is why we moved to an implicit static MAPDL model with our own USERMAT.**

---

## 3. Predicted 9-point questions, with model answers

**How to write a 9-point answer:**

1. Say what the result or figure shows: its axes, units and key numbers.
2. Explain the mechanism.
3. Check it against theory or the literature.
4. State the limitations.
5. Say what would fix or confirm it.

Use headings, one sketch, and numbers from the report.

### 3.1 ★★★ Explain the effect of mesh size and type on the sensitivity of porosity (density, G) and strain rate on the observed plastic deformation of the bracket.

*(This exact template went to 4 of 10 teams as their 9-point question.)*

**1. What was done.**

- **Mesh A:** the team's Workbench mesh, 7,304 quadratic SOLID186 elements of about 5 mm (7,240 hexahedra and 64 wedges, swept in 8 layers through 40 mm).
- **Mesh B:** each element split 2×2×2, giving 58,432 elements of about 2.5 mm, with the same geometry, supports and load (UY = +2 mm on the upper half of the bore). This is a uniform refinement, not a remesh.
- **Mesh C:** a Workbench 2024 R1 swept mesh, 6,696 elements: a different mesh topology at the same size.
- **Two materials** on meshes A and B: the softening JC-PINN USERMAT, and the hardening EP card.

**2. Results.**

| Quantity | JC-PINN, 5 → 2.5 mm | EP (hardening), 5 → 2.5 mm |
|---|---:|---:|
| Initial stiffness | **−0.11 %** (119.95 → 119.82 kN/mm) | −0.11 % |
| Peak reaction | **−9.8 %** (100.5 → 90.6 kN; the peak moves from UY 1.150 to 0.845 mm) | −0.69 % |
| Reaction at 1.15 / 1 / 2 mm | −19.2 / −14.3 / −10.3 % | −0.31 / −0.22 / −0.69 % |
| Maximum element plastic strain | 0.12 → 0.32 (**×2.66**, still rising; at the loaded bore) | ×1.51 (at the R10 fillet) |
| Elements beyond the data (EQPS > 0.0999) | 102 → 648 | – |

Mesh type: mesh C against mesh A gives the same stiffness (120.0 kN/mm), a peak of 102.9 against 100.5 kN (+2.3 %), and 93.0 against 86.3 kN at 2 mm (+7.8 %).

**3. Mechanism.**

- Elastic quantities are mesh-converged: the stiffness changes by only −0.11 %, so the supports and load carried over correctly.
- After yield, the JC-PINN **softens** (H ≈ −600 MPa). Strain localises into a band one element wide, the dissipated energy scales with the element size h, and the equations lose ellipticity. So the peak and the post-peak response depend on h.
- The hardening EP material changes by less than 0.7 %, which means **93–98 % of the JC-PINN's mesh sensitivity comes from softening**.
- Local peak strains are not converged for either material, because they sit at stress concentrations (the fillet and the edge of the load patch).

**4. Effect on the porosity sensitivity.**

- The porosity sweeps (density only: −0.17 %; G coupled: stiffness −7.85 %, peak −3.38 %, 2 mm −5.12 %) were run **on the 5 mm mesh only**.
- The **stiffness part** (−7.85 % = the G ratio) is mesh-independent, because elastic quantities are converged.
- The **peak and post-peak changes** are differences on the same mesh, so part of the mesh error cancels. But the finer mesh localises earlier (peak at 0.845 mm), so the post-peak porosity effect (−5.12 %) could change. This was **not tested**. State it as a limitation; repeating the sweep on mesh B would settle it.

**5. Effect on the strain-rate sensitivity.**

- In all FE runs the rate is a **fixed material constant** (10⁻⁴ s⁻¹), not computed from Δε/Δt. So the bracket study contains no rate sensitivity that the mesh could change.
- Rate sensitivity exists only at the material level: one decade is about 17 MPa, +25 % at the start of the curve and −16 % at the end.
- A genuinely rate-dependent (viscoplastic) formulation would add a time scale and **partly regularise** the softening, reducing the mesh sensitivity.

**6. The crack model.** PLANE183 with quarter-point tip elements, 2 mm elsewhere. The interaction-integral contours agree within 0.3 %, so K_I is converged. The first-yield estimate is **not** converged: the highest elastic stress per kN rises 3.788 → 4.775 MPa/kN (+26 %) on the 2.5 mm mesh (where that peak sits was not recorded), so the limit load falls from 35.9 to 28.5 kN, which only lengthens CL (conservative).

**7. Conclusion and remedy.** Stiffness and elastic stress ratios are reliable. The peak force, post-peak forces, local strains and post-yield porosity effects are **mesh-specific**: they are not a converged strength. Remedies:

- regularise the softening with a length scale (crack-band or fracture-energy scaling, nonlocal or gradient plasticity), or a calibrated viscous regularisation;
- run a three-mesh convergence study;
- refine around the bore and fillet.

### 3.2 ★★★ The literature reports that porosity strongly degrades LPBF parts. Your FE results show that φ 0 → 7.85 % changes the bracket's peak force by only −0.17 %. What is the reason for the discrepancy?

*(This mirrors Team 1's "failure should occur in the heat-affected zone, but the FE shows uniform stress".)*

**1. Our numbers.**

- Density only (G fixed at 24541 MPa): peak **−0.17 %** (100.6 → 100.4 kN), −0.27 % at 2 mm; the single-element value is −0.15 %.
- Material data: −0.34 % (all 72 of 72 matched pairs; 0.25/0.30/0.53 % at 30/100/200 °C).
- With G coupled by G = 25300(1 − φ): stiffness −7.85 %, peak **−3.38 %**, 2 mm **−5.12 %**.

**2. Reason 1: the data.** The simulations vary density **independently** of G. Density alone moves the stress by about 0.2 MPa per step, against about 22 MPa for temperature. Our model reproduces that small effect correctly: 0.31 % against 0.34 %, correlation 0.97. Equation 1's r fitted to 0, and the network carries the effect. So −0.17 % is the *partial* effect of density, not the effect of real porosity.

**3. Reason 2: the missing stiffness coupling.** In a real part, G falls with porosity, and G acts **16–19 times** more strongly. Coupled, the effect is about 20 times larger (−3.38 %). D5 is the **Voigt upper bound** (the stiffest possible), so −3.38 % is a **lower estimate**. Spherical pores (slope −1.88) or irregular lack-of-fusion pores would lower G faster.

**4. Reason 3: the homogenised J2 model.**

- There are no explicit pores, so no stress concentration (about 2 per pore) and no local yielding at pores.
- There is no void growth or coalescence (no Gurson-type model).
- J2 is pressure-insensitive, whereas porous metals yield earlier under triaxial tension.

**5. Reason 4: what the literature measures.** In LPBF AlSi10Mg, porosity mainly lowers **ductility (elongation) and fatigue life**, through pores acting as crack initiators. It lowers strength and stiffness much less at low porosity: a review note reports that up to about 5 % porosity correlates more with elongation than with stiffness. Our output is a **monotonic peak reaction** (strength-like), with no damage, fracture or fatigue in the material model, so it is the least porosity-sensitive quantity.

**6. Reason 5: fracture is handled separately.** In the CL check, porosity acts only through stiffness and the collapse load (limit load −2.3 %, residual strength −2.0 %), because no K_IC(φ) is known.

**7. Numerical caveats.** One mesh, one condition (100 °C, 10⁻⁴ s⁻¹), and post-peak values that are mesh dependent.

**8. Conclusion.** There is no contradiction. −0.17 % is the density-only partial effect in these simulations. A realistic porosity effect needs a measured G(φ), a porous-plasticity/damage model, a measured K_IC(φ) and a fatigue assessment.

### 3.3 ★★★ Explain the bracket's force–displacement plot (elastic, EP, JC-PINN). Why does the JC-PINN reaction fall after the peak? Is that reasonable?

**1. The axes.** x: imposed UY on the upper half of the Ø10 mm bore (0–2 mm). y: the reaction at the fixed mounting faces (kN, = −RFY). Second panel: the largest element von Mises stress (MPa).

**2. The curves.**

- Elastic: linear, 140.8 kN/mm, 281.5 kN at 2 mm.
- EP: same initial slope, yields, keeps hardening to 220.5 kN at 2 mm.
- **JC-PINN:** 120.0 kN/mm (E 65,279 against 76,600), peak **100.5 kN at 1.150 mm**, then **softens to 86.3 kN** at 2 mm. The maximum element stress saturates at **136.0 MPa**, the initial flow stress (136.06 MPa).

**3. Why it softens.** The material's flow stress *falls* with plastic strain (H < 0; 136.06 → 75.41 MPa over 0.0002–0.0999). Once a region has yielded, extra displacement concentrates there (at the loaded half of the bore), the stress in it falls, and so the reaction falls.

- **Displacement control** is what lets the solver follow this falling branch. Under force control, the solver could not pass the peak.
- 102 elements end beyond the data's strain range (held flat, flagged).

**4. Is it reasonable?**

- **Numerically:** yes, the run converged, and it is consistent with the material (the stiffness ratio is 0.852 = the E ratio; the peak stress equals the flow-curve peak).
- **Physically:** only as far as the input data are. Every one of the 73 supplied curves softens, and why is unknown (open question Q2). Possible causes: thermal or adiabatic softening, damage, recovery, or stresses that are engineering values after necking. These are **hypotheses**; we did not see the generator's documentation.
- **Most importantly:** the post-peak branch, and the peak itself, are **mesh dependent** (−9.8 % on the 2.5 mm mesh). So 100.5 kN is not a strength, not a failure load and not a design allowable.

**5. Why the EP curve is different.** A different material condition (yield 251 MPa, hardening, no recorded source): a reference, not a validation.

**6. Detail.** All porosity runs peak at UY = 1.150 mm because the peak is resolved only to the substep spacing (12 saved substeps).

### 3.4 ★★★ Justify the statement "the critical flaw length exceeds 30 mm and the bracket is limited by yield rather than by fracture." Why was 35.9 kN used? What are the limits?

**1. The load.** There is no service load (no wing-loads analysis), so we used the **capability-based limit load**:
$$P_L=\min\left(\frac{\sigma_y}{k_{vm}},\frac{P_{peak}}{1.5\times1.15}\right)=\min\left(\frac{136.06}{3.788},\frac{100.5}{1.725}\right)=\min(35.9,\ 58.3)=35.9\ \text{kN}$$
That is the load at which the R10 fillet first yields.

- **Damage tolerance (14 CFR 25.571(b)):** a cracked structure must carry **limit** load, as ultimate, with no extra 1.5 factor.
- 41.3 kN (× 1.15 fitting factor) is used as a sensitivity.

**2. The model.**

- 2D plane strain (the bracket is a 40 mm extrusion; PLANE183), with a through-thickness edge crack at the point of highest tension on the R10 fillet, a = 1–30 mm (the crack line leaves the section at about 39 mm).
- **K_I** from linear elastic runs by the interaction integral: k(a) = K_I/P, from 0.199 at 1 mm to 0.577 MPa√m per kN at 30 mm.
- **Collapse load P_C** from JC-PINN USERMAT runs at φ = 0/4/7.85 % (G coupled).

**3. The assessment (BS 7910 Option 1 FAD):**

- K_r = kP/K_mat and L_r = P/P_C;
- failure curve f(L_r) = (1 + L_r²/2)^(−1/2)[0.3 + 0.7e^(−μL_r⁶)], with μ = min(0.001E/σ_y, 0.6), cut off at L_r = 1 (a softening material carries nothing above its peak);
- K_mat = 36/40/50 MPa√m (literature; no K_IC(φ) known).

**4. The weakest case (a = 30 mm, φ = 7.85 %, K = 36).**

- At 35.9 kN: K_I = 20.73 MPa√m, K_r = 0.576, L_r = 0.719, f = 0.853, so the point is **inside** the FAD.
- Failure only at P_f = **44.80 kN**, which is above 41.3 kN. Reserve factor 1.248 (1.236 with the second peak).
- No modelled crack fails at any φ or K_mat, so **CL > 30 mm**: a bound, not a value.

**5. "Limited by yield."** The limit load is set by first yield at the fillet. Even a 30 mm crack still carries 1.25 × that load. So yielding, not crack instability, limits the bracket at its own limit load.

**6. Limits, and which way each one pushes CL:**

| Limit | Direction |
|---|---|
| Limit load not mesh converged: 28.5 kN on the 2.5 mm mesh | Lower load → longer CL (conservative) |
| 2D collapse 12.4 % below 3D | Conservative |
| 2D fillet tension 5.0 % low | Not conservative; but scaling K_I up by 5.2 % still gives 43.3 kN > 41.3 kN |
| Toughness: K = 20 MPa√m (outside the band) | CL ≈ 23.4–23.5 mm |
| Scope | Static, not fatigue; simulated data; no experiments |

**7. Do not move the load to get CL inside 30 mm.** That would be choosing the input from the answer.

### 3.5 ★★ The control without Equation 1 scored better than the JC-PINN. Explain the result and justify submitting the JC-PINN.

- **The control** is the same network, recipe, splits and seeds, with Equation 1 replaced by a constant (σ = A·exp(δ), A = the mean training stress). It was run post-hoc and not used for selection.
- **Its scores:** test **0.338** against 0.439 MPa; unseen groups **5.629** against 6.235; score 3.472 against 4.166. That is better everywhere, even though the JC-PINN was the best of 14 settings.
- **Why:** Equation 1 imposes one curve shape on every condition (end/start ratio 0.476, while the data range from 0.06 to 0.71). The network spends capacity undoing that shape. The physics penalty also did not help (λ = 0 was selected), because Equation 1 is about 10 % off where data are missing.
- **What really helped:** the training recipe. Strong weight decay (α = 1), the multiplicative log-space output and Adam followed by L-BFGS brought the unseen-group error from 11.90 (plain MLP) to about 6. The control shares that recipe.
- **Why we kept the JC-PINN:**
  - the project's question was whether Equation 1 can govern an ML material law;
  - it gives interpretability (7 named constants, correct trends, a physical starting point);
  - switching to the control after seeing test scores would break the lock-then-test protocol;
  - the user decided to submit the locked model (A3), and we report the control openly.

### 3.6 ★★ Explain the table of test error by condition and the selection heatmap. Why are some conditions hard?

- **Test by condition:**
  - JC-PINN error is below 1 MPa everywhere;
  - the **weakest** is 30 °C, 10⁻⁴ s⁻¹ (0.803 MPa): 8 test cases but only **1 training case**, and the 8 worst test cases are all there;
  - the best are 200 °C, 10⁻³ (0.143) and 30 °C, 10⁻³ (0.182).
- **Equation 1 alone** is 2.9–13 MPa. Its error tracks the shape mismatch: smallest where the data's end/start ratio (0.48) equals Equation 1's fixed 0.476 (30 °C, 10⁻³), largest where the data soften far more (200 °C: 0.21) or far less (30 °C, 10⁻⁵: 0.71).
- **The plain MLP** is lower everywhere (0.05–0.26). A random case split is mostly interpolation between near-duplicate neighbours, which a lightly regularised MLP does best.
- **The heatmap (hidden groups, training only).** Hiding 100 °C or 200 °C at 10⁻⁵ s⁻¹ is hard for every setting:
  - **200 °C, 10⁻⁵** is a single irregular case (case 60, collapsing to 0.06 of its start stress): 17.1 MPa for the JC-PINN, 42.4 for Equation 1;
  - when **100 °C, 10⁻⁵** is hidden, the only slow-rate neighbours left are 30 °C (end/start ratio 0.71) and case 60 at 200 °C (0.06), so the model must interpolate between two very different shapes. This is our reasoned explanation, not a tested one.
- **Selection score:** ½(case CV + mean of the 9 group errors). λ = 0, joint constants: CV 2.098, groups 6.235, score 4.166.

---

## 4. "Explain the following statement (taken from the report)": the likely quotes

Five of ten teams got a quoted sentence. These are the sentences from our report most likely to be picked, with the 4-point answer in brief.

| # | Statement from our report | What to say |
|---|---|---|
| 1 | "The model multiplies Equation 1 by exp(δ), where δ is a small neural correction (5–16–16–1, 385 weights) whose output starts at zero, so the untrained model *is* Equation 1." | The output layer (w₃, b₃) is initialised to 0, so δ = 0 and exp(δ) = 1, giving σ̂ = σ_JC. Training adds only what Equation 1 cannot explain, mainly the condition-dependent curve shape. Mean \|δ\| on test is 0.47, so the correction does real work. |
| 2 | "Equation 1's separable form therefore buys interpretability and a physical backbone, not accuracy." | Control without Equation 1: test 0.338 against 0.439, groups 5.63 against 6.23. A separable law gives one curve shape (ratio 0.476) for every condition; the network must undo it. The gain is 7 named constants, correct signs, positivity and a physical start. |
| 3 | "The physics residual therefore did not help on this data." | 14 settings (none / level λ 10⁻³–10⁻¹ / trend λ 10⁻⁴–10⁻²) × frozen/joint, selected on training data only. λ = 0 won (score 4.166); every penalty was worse. Equation 1 is about 10 % off where data are missing, so pulling towards it adds error. |
| 4 | "The porosity exponent stays at its lower bound in both fits, although the data do contain a small, consistent porosity effect." | The data imply r ≈ 0.041 (0.34 % over 0–7.85 %, 72/72 pairs), but 0.3 MPa is lost under Equation 1's roughly 10 MPa misfit, so least squares puts r at 0. The network carries it through its density input (0.31 %, correlation 0.97). |
| 5 | "Each history is interpolated onto a common grid of 120 strains … so that long, slow-rate runs do not dominate by row count." | Rows: 100,000 at 10⁻⁵, 10,000 at 10⁻⁴, 1,000 at 10⁻³ s⁻¹. Without resampling the slow cases would dominate the loss. 120 points per curve means equal weight per simulation; the split is by case, so there is no leakage. |
| 6 | "The model was locked before the 37 test simulations were read, and then scored once." | The SHA-256 of `equation.json` was written to `selection_lock.json` first, and the verifier checks the order. The test is still not blind: earlier project stages explored these cases. |
| 7 | "The data's total strain E11 is read as equivalent plastic strain … Elastic stiffness comes from G and an assumed Poisson's ratio of 0.33." | The data have no elastic segment, so E11 cannot be split (decision M4). The USERMAT adds elasticity E = 2G(1 + ν) = 65,279 MPa. Error of the mapping: the elastic strain at yield ≈ 136/65,279 ≈ 0.002, large against 0.0002 and small against 0.1. |
| 8 | "Conditions outside the data are flagged in a state variable, not clamped." | SVAR3 flag bits: 1 = EQPS > 0.0999 (stress held flat); 2 = T below 30 or above 300 °C, or rate, density or G outside the data; 4 = 200 < T ≤ 300 °C. Clamping would hide extrapolation; flagging makes it visible (102 flagged elements at 2 mm). |
| 9 | "Two checks tie the bracket run to the material." | (i) Stiffness ratio 120.0/140.8 = 0.852 = 65,279/76,600, the E ratio; (ii) peak element stress 136.0 MPa = the flow-curve peak 136.06 MPa. |
| 10 | "The response after yield is therefore mesh dependent, and the bracket forces are not a converged strength." | 5 → 2.5 mm: stiffness −0.11 % but peak −9.8 %, post-peak up to −19.2 %, EQPS 0.12 → 0.32; EP only ≤ 0.7 %. Softening localises; a length scale (regularisation) is needed. |
| 11 | "[G = 25300(1 − φ)] is the upper bound … Effects computed with it are a lower estimate." | Voigt (uniform strain) bound: no pore shape gives a stiffer solid. Real or spherical pores lower G faster (slope −1.88), so the true porosity effect is larger than −3.38 %. Advantage: G stays inside the data, so there is no extrapolation. |
| 12 | "A crack check of an aircraft structure is a damage-tolerance residual-strength check … with no further factor of 1.5." | 14 CFR 25.571(b): the cracked part must carry limit load as ultimate. So CL is assessed at P_L = 35.9 kN (41.3 kN with the 1.15 fitting factor as a sensitivity), not at 1.5 × P_L. |
| 13 | "Unlike a pure linear-elastic estimate, the diagram stays valid when the ligament yields, because L_r accounts for plastic collapse." | LEFM needs small-scale yielding. At σ_y ≈ 136 MPa the Irwin plastic zone is 3–31 mm for K = 20–60, as large as the cracks. The FAD combines fracture (K_r) with collapse (L_r = P/P_C). |
| 14 | "k(a) does not depend on E, and so not on porosity." | In a linear elastic body at fixed ν, the stress field for a given load does not depend on E, so neither does K_I per kN. Porosity therefore enters CL only through P_C and the limit load. |
| 15 | "The bracket is limited by yield, not by fracture." | At P_L, even a 30 mm crack carries 44.80 kN (RF 1.248). The limit load itself is set by first yield at the fillet. |
| 16 | "With joint fitting the constants and δ share the work, so the constants are best read as a physical backbone rather than as stand-alone material constants." | Non-identifiability: A falls from 149 to 88 and m spans 1.0–5.4 across seeds; exp(δ) compensates. Quote the calibrated set (A 148.77 …). |

### 4.1 "Explain the x- and y-values. Is it reasonable?": our figures

| Figure | x / y | Key reading | Reasonable? What to flag |
|---|---|---|---|
| Training curves (`fig_data`) | E11 (–) / Svm (MPa) | 36 curves, all soften; hotter is lower; case 60 collapses | The softening is in the data; its cause is unknown (Q2) |
| Equation 1 fit (`fig_eq1_fail`) | E11 / Svm | Dashed separable fit misses the shape most at 200 °C | Expected: one shape for every condition |
| Training (`fig_training`) | step / loss (log) · E11 / Svm | Loss 0.171 → 0.0028; the curve moves from Equation 1 to the data | Normal Adam then L-BFGS behaviour |
| Selection heatmap (`fig_selection`) | hidden group / setting, colour = RMSE (MPa) | Row 1 (λ = 0, joint) best; 10⁻⁵ s⁻¹ groups hard | Group scores were part of selection, so slightly optimistic |
| Test points (`fig_test_points`) | simulated / predicted (MPa) · error histogram · error against strain | R² 0.99952, 94.9 % within ±1 MPa, error largest at the end of the curves | Yes; random split, not blind |
| Comparison bars (`fig_comparison`, `fig_groups`) | model / RMSE (MPa) | Test: 7.37 / 0.439 / 0.338 / 0.143. Groups: 13.95 / 6.235 / 5.629 / 11.90 | The control is better; the MLP is better on test only |
| Porosity pairs (`fig_porosity`) | φ (%) / stress drop (%) | Data 0.34 %, model 0.31 % at 7.85 % | Tiny, because density is varied independently of G |
| Bracket F–u (`fig_bracket`) | UY (mm) / reaction (kN) · maximum element von Mises (MPa) | 140.8 / 120.0 kN/mm; peak 100.5 kN at 1.150 mm, then 86.3 kN | Elastic 690 MPa is unphysical; the softening branch is mesh dependent |
| Mesh (`fig_mesh`, `fig_mesh_ep`) | UY / reaction · EQPS | −9.8 % peak (USERMAT) against ≤ 0.7 % (EP) | Shows localisation, not convergence |
| Residual strength (`fig_crack_residual`) | crack length a (mm) / P_f (kN) | Every curve stays above 35.9 and 41.3 kN; minimum 44.80 kN | CL > 30 mm is a bound |
| CL against load (`fig_crack_cl_load`) | pin load (kN) / CL (mm) | 60 kN: 23.93 → 23.45 mm (φ 0 → 7.85 %) | Sensitivity loads, not design loads |

### 4.2 Quick ML-method questions (2–4 points)

- **Why split by case and not by row?** Rows of one curve are near-duplicates; a row split leaks them into the test set and flatters the score.
- **Why also group holdouts?** A random case split tests interpolation. Hiding a whole temperature/rate group tests prediction at an unseen condition.
- **What is RMSE, and how is it averaged?** RMSE per curve = √(mean of the squared point errors over 120 points); then the mean over curves, so each simulation counts equally (0.439). The pooled point RMSE is 0.504.
- **Over-fitting?** No: training fit 0.356 against test 0.439 MPa, and the five copies' mean spread (standard deviation) is 0.104 MPa.
- **Why an ensemble, and why a geometric mean?** It averages seed noise (better than 4 of 5 members), and the geometric mean matches the log-space model and keeps stress positive.
- **Why weight decay α = 1?** α = 0.001 let exp(δ) blow up away from the data (fold error 25.3 MPa); α = 1 gave 2.4 MPa (a training-fold check).
- **What are collocation points?** 4,096 Sobol points up to 300 °C where the physics residual is evaluated. There are no data there; with λ = 0 they impose nothing.
- **Why Adam then L-BFGS?** Adam is robust from a poor start; L-BFGS is a precise quasi-Newton method on a small, smooth, full-batch problem.
- **Is it a PINN?** A constitutive PINN by construction (physics in the architecture, residuals tested by autograd), but with λ = 0 it is best called an equation-backbone hybrid. It is not a PDE/equilibrium PINN.
- **How was it verified?** An independent NumPy re-implementation reproduces the predictions to about 3 × 10⁻¹³ MPa, and the FAST rebuild reproduced the weights exactly.

---

## 5. Part A: the LOCA case study (sample paper)

### 5.1 What each topic contains

| Topic | Content in one line |
|---|---|
| T1 Light-water reactor | PWR basics: water as coolant and moderator, primary and secondary loops, pressure vessel, UO₂ fuel in Zircaloy rods, refuelling |
| T2 Zr alloys | Why Zr: neutron absorption 15× lower than stainless steel, corrosion resistance (protective oxide, second-phase particles), adequate strength; but **anisotropic** and prone to **hydrogen embrittlement** |
| T3 Zr in the fuel assembly | Cladding = **first barrier**; normal operation 280–320 °C; multiaxial loads (pressure difference, pellet expansion); corrosion → **H pick-up**; irradiation → **⟨a⟩, ⟨c⟩ dislocation loops** → hardening, ductility loss, **irradiation creep and growth**; in LOCA/RIA, heating at **5–100 °C/s above the β-transus**, **ballooning**, quench; afterwards **oxide + O-stabilised primary α + Widmanstätten secondary α**; hcp anisotropy changes the elastic and plastic behaviour |
| T4 Fukushima | LOCA from **loss of power to the coolant pumps** → decay heat not removed → meltdowns; **H₂ explosions from Zr–steam oxidation** |
| T5 LOCA | Three barriers (cladding, primary circuit, containment); initiators (pipework, CVCS, pressuriser surge line, control-rod housings, valves); small to large breaks; large-break LOCA a postulated design-basis accident in the USA but excluded in France; the **ENIGMA** code needs better **creep, oxidation, hydriding, phase change and failure** at high T |
| T6 Phases | hcp α (cladding) and bcc β (pressure tubes); **Nb is a β stabiliser** (< 0.6 % Nb: α only); composition table (Zircaloy-2/4, M5, ZIRLO, Opt ZIRLO, Zr-2.5Nb); Zr–Nb phase diagram (monotectoid 610 °C, α′ and ω) |
| T7 Microstructure | Cold-worked (elongated, wavy) against recrystallised (equiaxed) grains; β nucleates at α grain boundaries (allotriomorphs) and inside grains (plates); β is not retained at room temperature, so in-situ or reconstruction methods are needed |
| T8 Deformation | α slip: prismatic ⟨a⟩, basal ⟨a⟩, pyramidal ⟨a⟩, pyramidal ⟨c+a⟩, plus **twinning**; β in Zircaloy-4 above 830 °C; bcc slip {110}, {112}, {123}⟨111⟩; **high-temperature β behaviour not reported** |
| T9 LOCA data | Temperature, ΔT, pressure (about 7 MPa → about 0.2 MPa in about 40 s: blowdown) and break mass flow, with and without a **reverse-flow restriction device (RFRD)** (ΔT up to about 240 K) |
| T10 Sample LOCA FE | REBEKA burst test replica: **2D axisymmetric** Zircaloy-4 tube (ID 9.3, OD 10.75, 200 mm long), **spherical caps**, top fixed / bottom radial only, internal **P = 6, 10, 14 MPa**, **573 K + 1 K/s**, a **1 % hot spot** at the centre, **4 elements through the thickness, 300,000 elements**; hoop stress as the burst indicator (no fracture model); **physics-based creep against a simplified power law**: same at 6 and 10 MPa, physics-based bursts earlier at 14 MPa (about 823 K) because of the **primary-creep transient**, core diffusion and solute effects, which the history-free power law misses |

### 5.2 Which passages answer which question

| Topic | Q1 microstructure and scales | Q2 phase transformation | Q3 multiscale FEM | Q4 ML for scale bridging | Q5 avoid LOCA? |
|---|:---:|:---:|:---:|:---:|:---:|
| T1 | | | context (pressures, temperatures) | | system design |
| T2 | ✓ anisotropy, oxide, particles, H | | | | material choice |
| T3 | ✓✓ loads, H, loops, creep/growth, LOCA microstructure | ✓✓ β-transus, quench products | ✓ multiaxial loads, temperatures | ✓ what must be predicted | ✓ cladding = barrier 1 |
| T4 | | | | | ✓✓ cause and H₂ |
| T5 | | ✓ "phase change" gap | ✓ ENIGMA gaps | ✓ ENIGMA gaps | ✓✓ barriers, initiators |
| T6 | ✓ phases, composition | ✓✓ Nb, phase diagram | | ✓ inputs | |
| T7 | ✓ grains, texture | ✓ β nucleation, texture memory | | ✓ inputs | |
| T8 | ✓✓ slip, twinning | ✓ β slip, data gap | ✓ CP law | | |
| T9 | | | ✓ thermal-hydraulic BCs | ✓ training data | ✓ RFRD mitigation |
| T10 | ✓ creep mechanisms | ✓ burst T against transus | ✓✓ geometry, BCs, mesh, outputs | ✓✓ history dependence | |

### 5.3 Model answers (5 points each)

#### Q1. What microstructural features may control the LOCA condition? How do you account for them in macroscale LOCA simulations (length scales, model selection, key governing equations)?

**Features, each with its evidence from the case study:**

1. **Phases and their transformation** α(hcp) ↔ β(bcc), α′, ω (T3, T6, T8). Heating above the β-transus changes the crystal structure and the properties.
2. **Texture and hcp anisotropy** (T2, T3, T7). The elastic, plastic and creep response depends on direction; RD/TD/ND textures come from processing.
3. **Grain size and morphology**: cold-worked against recrystallised; prior-β grains and Widmanstätten α plates after the quench (T3, T7).
4. **Alloying and solutes**: Sn, Fe, Cr, Ni, **Nb** (β stabiliser), **O** (α stabiliser) (T6). Solute strengthening and ageing affect creep (T10).
5. **Second-phase particles** (T2): corrosion behaviour.
6. **Oxide (ZrO₂) and oxygen-stabilised α layers** (T3 micrograph): brittle, and they reduce the load-bearing wall.
7. **Hydrogen and hydrides** (T2, T3): embrittlement.
8. **Dislocation structure**: irradiation ⟨a⟩/⟨c⟩ loops (hardening, ductility loss); slip systems and twinning (T8); creep mechanisms such as glide, climb and core diffusion (T10).
9. **Irradiation creep and growth** (T3): dimensional change before the accident.

**Length scales, models and governing equations (Background):**

| Scale | Size | Features | Model | Key equations | Passes up |
|---|---|---|---|---|---|
| Electronic / atomic | Å–nm | O, Nb, Sn, H in Zr; diffusion; core structure | DFT, MD | Kohn–Sham; $m_i\ddot{\mathbf r}_i=-\nabla_iU$ | energies, diffusivities, CRSS, mobility |
| Defect / dislocation | nm–µm | loops, dislocation density, solute drag | DDD, cluster dynamics | Peach–Koehler $\mathbf f=(\boldsymbol\sigma\mathbf b)\times\boldsymbol\xi$; Orowan $\dot\gamma=\rho_d bv$; Taylor $\tau=\alpha\mu b\sqrt{\rho_d}$ | hardening and creep laws |
| Grain / polycrystal | µm–mm | grains, texture, α/β, slip, twinning, transformation | **crystal plasticity** (CPFE, EVPSC/VPSC, FFT), phase field | Schmid $\tau^\alpha=\boldsymbol\sigma:\mathbf P^\alpha$; $\dot\gamma^\alpha=\dot\gamma_0\left\lvert\tau^\alpha/\tau_c^\alpha\right\rvert^{1/m}\mathrm{sgn}\,\tau^\alpha$; Kocks–Mecking $d\rho_d/d\gamma=k_1\sqrt{\rho_d}-k_2\rho_d$; JMAK | anisotropic, phase-dependent creep and plasticity law |
| Component | mm–m | tube wall 0.725 mm, length 200 mm; ballooning, burst | macroscale FE (axisymmetric), thermo-mechanical | $\nabla\cdot\boldsymbol\sigma=\mathbf 0$; $\rho c_p\dot T=\nabla\cdot(k\nabla T)+\dot q$; creep $\dot\varepsilon=A\sigma^n e^{-Q/RT}$ or physics-based; oxidation $\delta^2=K_0e^{-Q/RT}t$ | hoop stress and strain, burst T and time |

**Bridging:**

- **hierarchical**: fit parameters at one scale and pass them up;
- **concurrent**: FE² or CPFE inside the component model;
- **an ML surrogate of the mesoscale model inside a user material** (UMAT in Abaqus, USERMAT in ANSYS), exactly as our project did (JC-PINN → USERMAT, verified to 1.2 × 10⁻⁵ MPa).

**Model choice:** crystal plasticity, because of the texture, anisotropy and slip/twinning (T8); dislocation-based creep, because primary and steady-state creep differ (T10); kinetic laws for transformation, oxidation and hydrogen.

#### Q2. Is it necessary to account for phase transformation in LOCA simulations? If so, how, within a multiscale framework?

**Yes, in general:**

- In a LOCA the cladding heats **above the β-transus** at 5–100 °C/s (T3). hcp α becomes bcc β, with **different slip systems** (T8) and different creep strength and anisotropy (T3).
- The quench then produces O-stabilised primary α and **Widmanstätten α**, which control post-quench ductility (T3 micrograph).
- **Nb alloys** (M5, ZIRLO, about 1 % Nb, T6) have a lower transus (Zr–Nb monotectoid at 610 °C), so the transformation starts earlier.
- The industry code **ENIGMA lists "cladding phase change"** as a needed enhancement (T5).
- **Fast heating shifts the transformation** away from equilibrium, so *kinetics*, not just the phase diagram, are needed.

**Nuance that earns marks:** in the T10 sample (1 K/s, 6–14 MPa), the bursts lie between about **823 K** (P = 14 MPa, stated in the text) and about **1,000–1,050 K** (P = 6 MPa, read from the plot), roughly 550–770 °C. That is **below** the Zircaloy-4 α → β start (830 °C ≈ 1,103 K, T8), so this particular simulation could stay α-only. But the lowest-pressure case is already close to the transus. Lower pressures (later, hotter burst), faster real heating rates, Nb alloys and the quench stage do need the transformation.

**How to include it:**

1. **Equilibrium:** phase fractions against T and composition (Nb, O, H) from CALPHAD or the phase diagram (T6).
2. **Kinetics:** JMAK, $f_\beta=1-\exp[-(kt)^n]$ with $k=k_0e^{-Q/RT}$ (or Leblond's model) for heating and cooling at the actual rates; Koistinen–Marburger for martensitic α′ on a fast quench.
3. **Phase-specific laws:** crystal plasticity with hcp α slip and twinning, and bcc β slip ({110}, {112}, {123}⟨111⟩), or phase-specific creep laws. Combine them by a rule of mixtures or self-consistent homogenisation (for example iso-stress: $\dot\varepsilon=f_\alpha\dot\varepsilon_\alpha(\sigma)+f_\beta\dot\varepsilon_\beta(\sigma)$).
4. **Transformation strain** (volume change) and **transformation-induced plasticity**.
5. **Texture inheritance** through the **Burgers orientation relationship** {110}β ∥ (0001)α, ⟨111⟩β ∥ ⟨11-20⟩α, with variant selection (T7 sources).
6. **In the FE model:** the phase fraction is a **state variable** in the user material (UMAT/USERMAT), updated each increment from the temperature history.
7. **ML:** a surrogate for f_β(T, Ṫ, composition, time) and for the phase-specific creep law, trained on mesoscale simulations and dilatometry or in-situ diffraction data.
8. **The data gap:** high-temperature β behaviour is not reported (T8), so experiments are needed.

#### Q3. Detail the multiscale FEM simulation for LOCA: model geometry, boundary conditions and multiscale constitutive law. List the key output variables.

**Geometry (T10):**

- Zircaloy-4 tube: ID 9.3 mm, OD 10.75 mm (wall 0.725 mm), length 200 mm.
- **Spherical end caps**, to avoid end stress concentrations.
- **2D axisymmetric** (rotational symmetry), for efficiency.
- Optional: the pellet and helium gap (T3), for pellet–cladding interaction.

**Boundary conditions:**

- **Mechanical:** top of the cap fixed in all DOFs; bottom of the cap free only radially; **internal pressure** P = 6, 10, 14 MPa (in a real LOCA the coolant pressure drops from about 7 to about 0.2 MPa (T9), so the net outward pressure *rises*, which causes ballooning).
- **Thermal:** a ramp from 573 K at 1 K/s (a real LOCA is 5–100 °C/s, T3), with a **1 % hot spot** at mid-length to fix the burst location. A coupled analysis would take its thermal BCs from thermal-hydraulics (T9 temperature, blowdown, RFRD), plus coolant heat transfer and the quench.

**Mesh:** 4 elements through the wall, refined at the centre, 300,000 elements. A mesh-convergence check is essential, because burst is a localisation problem. Our project showed that a softening law gives a 9.8 % mesh sensitivity.

**Multiscale constitutive law:**

- thermal creep, physics-based (dislocation and solute mechanisms; **primary + steady-state, history dependent**) against the simplified power law $\dot\varepsilon=A\sigma^n e^{-Q/RT}$;
- texture anisotropy (Hill coefficients from crystal plasticity);
- phase-fraction dependence (Q2);
- oxidation and hydrogen embrittlement (lower effective wall thickness, lower ductility);
- implemented as a **user material with a consistent Jacobian** (Abaqus UMAT or ANSYS USERMAT), or as an ML surrogate in one.

**Key outputs:**

- **hoop stress** at the centre outer surface against time and temperature (its sharp rise is the burst indicator, T10);
- **hoop strain / radial displacement** (ballooning), wall thinning, creep strain and **creep rate**;
- **burst time, temperature and pressure**;
- the temperature field and peak cladding temperature (T9 ΔT);
- β fraction; oxide thickness / equivalent cladding reacted; hydrogen uptake;
- **flow-channel blockage** (coolability), stress triaxiality, post-quench ductility.

**Hand check that impresses examiners:** the elastic hoop stress at the outer surface is $\sigma_\theta(b)=2Pa^2/(b^2-a^2)=5.95P$, which gives **35.7 / 59.5 / 83.3 MPa** for P = 6/10/14 MPa. That matches the plotted plateaus (about 36 / 61 / 85 MPa). The thin-wall formula Pr/t would over-predict (41.5 / 69.1 / 96.8 MPa).

#### Q4. If ML is used for scale bridging to simulate LOCA, what is the best ML model? State the minimum performance requirements for such a safety-critical application.

**Where ML fits:** a macroscale LOCA run (300,000 elements × thousands of increments) cannot call crystal plasticity or phase-field models at every point. An ML surrogate of the mesoscale law sits in the user material (UMAT in Abaqus, USERMAT in ANSYS) and returns stress, internal variables and the Jacobian. That is exactly our project's route (JC-PINN → USERMAT).

**Best model (justified):** a **physics-informed, history-dependent network with uncertainty quantification**:

- *physics backbone × learned correction*, as in our JC-PINN: for example a creep or phase-kinetics law × exp(δ), starting as the physical law;
- *recurrent or physics-embedded RNN (GRU/LSTM) with internal variables* (creep strain, dislocation density, β fraction, O/H content, oxide thickness), because **T10 shows that loading history (primary creep) changes the burst** and a history-free law fails at 14 MPa;
- *physics constraints*: the creep rate rises with σ and T, dissipation is non-negative, the β fraction rises on heating;
- *an ensemble or Bayesian model* for uncertainty;
- *inputs*: T, Ṫ, stress state, time, composition (T6), texture or microstructure state (T7), irradiation dose (T3).

Not a plain MLP or tree model: no history, no physics, poor extrapolation (our plain MLP: 11.90 MPa on unseen conditions against 6.23 for the hybrid), and trees cannot be differentiated, so they cannot give a Jacobian.

**Minimum performance requirements:**

| Requirement | Why / how to show it |
|---|---|
| Accuracy on **independent, held-out conditions**, not just a random split | Burst T and strain within the experimental scatter (our archived screen: mean normalised error < 5 %, worst < 10 %) |
| **No non-conservative bias** | Must not over-predict burst temperature or time |
| **Calibrated uncertainty** | Ensembles, Bayesian methods or GP; intervals that cover the data |
| **Physical consistency** | Monotonic trends, positive dissipation; sign checks (we had 0 % violations in the data range) |
| **Range awareness** | Flag extrapolation (like our USERMAT flags); training data must cover α, α+β and β, and 5–100 °C/s |
| **Differentiable with a consistent tangent; numerically robust** | Implicit FE convergence, cut-back on failure |
| **Fast** | Milliseconds per call |
| **Verified and validated** | Locked before testing, independent re-implementation, verified against the mesoscale model, validated on REBEKA-type burst tests |
| **Mesh-objective** | Regularised if the law softens |
| **Traceable** | Documented data, versions and QA for regulatory acceptance |

#### Q5. Can LOCA be avoided using multiscale material modelling? If so, how? If not, propose an alternative.

**It cannot be avoided by material modelling alone.** LOCA is initiated at the **system level**: breaks in primary or secondary pipework, CVCS lines, the pressuriser surge line, control-rod housings or valves (T5), or **loss of power to the coolant pumps** (Fukushima, T4). Material models do not stop a valve failing or the power going out.

**What multiscale modelling *can* do:**

- **Reduce the likelihood:** model pipe and weld degradation (stress-corrosion cracking, fatigue, ageing), with leak-before-break assessments and digital-twin-based inspection.
- **Mitigate the consequences:**
  - design **accident-tolerant cladding** (Cr-coated Zr, FeCrAl, SiC/SiC) to cut the **Zr–steam reaction (Zr + 2H₂O → ZrO₂ + 2H₂)** that caused Fukushima's H₂ explosions (T4);
  - optimise alloy, texture and microstructure (Nb content, recrystallised against cold-worked; T6, T7) to delay ballooning and burst and keep a **coolable geometry**;
  - give codes such as ENIGMA better creep, oxidation, phase-change and failure models (T5), for realistic safety margins (for example the classic US ECCS limits: peak cladding temperature ≤ 1204 °C, local oxidation ≤ 17 %).

**Alternative / complementary engineering solutions:**

- **reverse-flow restriction devices** (T9: cladding ΔT reduced by up to about 240 K);
- emergency core cooling (accumulators, high- and low-pressure injection);
- **passive safety** (gravity-driven injection, natural circulation, passive containment cooling);
- **diverse, redundant power** for the pumps (the Fukushima lesson);
- **hydrogen mitigation** (passive autocatalytic recombiners);
- defence in depth across the three barriers (T5);
- leak detection and in-service inspection.

**Conclusion:** modelling cannot remove the initiating event, but it reduces its probability and keeps barrier 1 (the cladding) intact long enough for the safety systems to act.

---

## 6. Part A tomorrow: a template for an unseen case study

Tomorrow's case study will probably be on a different topic, but the **five question types** are likely to repeat. Read the case study with a pencil, and label each topic with the question type it feeds: **M** (microstructure), **P** (a key mechanism such as phase change or creep), **F** (FE set-up), **ML**, **S** (system / safety).

| Question type | How to structure the answer | Pull from the case study |
|---|---|---|
| **1. Which microstructural features control the problem? How do you put them into the macroscale model?** | List 6–9 features, each with case-study evidence. Then the **length-scale table** (atomic → defect → grain → component), the model at each scale, the governing equation at each scale, what is passed up, and how the scales are bridged (hierarchical, concurrent, or an ML surrogate in a user material: UMAT in Abaqus, USERMAT in ANSYS) | Microstructure figures and text: phases, texture, grains, defects, environment (H, O, irradiation) |
| **2. Is mechanism X necessary? How do you include it?** | "Yes, because …" with evidence (temperatures, rates, a change of crystal structure, a code gap), **plus a nuance** where it is *not* needed (for example a case below the threshold). Then how: thermodynamics → kinetics → phase- or mechanism-specific law → homogenisation → a state variable in the user material (UMAT/USERMAT) → ML surrogate → validation data | Phase diagrams, temperatures and rates, the "needs enhancement" sentences |
| **3. Detail the multiscale FEM: geometry, BCs, constitutive law, outputs** | Geometry with dimensions; symmetry (2D axisymmetric, plane strain); mesh (refined where the action is; convergence check); mechanical and thermal BCs and loading; constitutive law (physics-based, anisotropic, history-dependent, a user material (UMAT/USERMAT) with a consistent Jacobian); output list; **a hand check** (Lamé, beam theory) | The sample simulation, the experimental data, the loading description |
| **4. ML for scale bridging: the best model and its minimum requirements** | Where ML sits (a surrogate of the mesoscale law in the user material, UMAT or USERMAT); the best model (**physics-backbone × correction**, history-aware if the loading is a history, with UQ); why not a plain MLP or trees; a **requirements table** (accuracy on held-out conditions, conservatism, UQ, physical consistency, range flags, differentiable tangent, speed, V&V, mesh objectivity, traceability) | Data figures (which inputs), "history" statements |
| **5. Can the failure be avoided with multiscale modelling? If not, an alternative** | Usually **no, not by itself**: name the initiating events. Then what modelling *can* do (lower the probability, mitigate the consequences, set margins, design better materials or coatings). Then engineering alternatives (redundancy, passive systems, devices, inspection, defence in depth) | Accident descriptions, causes, mitigation devices |

**Equations worth having ready (Background):**

- Hall–Petch: $\sigma_y=\sigma_0+kd^{-1/2}$
- Taylor: $\sigma=\sigma_0+M\alpha\mu b\sqrt{\rho_d}$
- Kocks–Mecking: $d\rho_d/d\varepsilon=k_1\sqrt{\rho_d}-k_2\rho_d$
- Orowan: $\dot\gamma=\rho_d bv$
- Schmid and crystal-plasticity flow rule (Q1 table above)
- Johnson–Cook (Section 2, C1)
- Norton creep: $\dot\varepsilon=A\sigma^n e^{-Q/RT}$
- JMAK: $f=1-\exp[-(kt)^n]$; Koistinen–Marburger: $f_m=1-e^{-\alpha_{KM}(M_s-T)}$
- Fourier heat equation and equilibrium $\nabla\cdot\boldsymbol\sigma+\mathbf b=\mathbf 0$
- Lamé (thick cylinder) and thin-wall $\sigma_\theta=Pr/t$
- LEFM: $K=Y\sigma\sqrt{\pi a}$
- Gurson (porous plasticity)
- J2 return mapping and the consistent tangent (Section 2, A1)

**Use our project as evidence in Part A.** "In our term project we bridged the material scale to the component with ML: a JC-PINN locked on 36 simulations, generated into an ANSYS USERMAT verified to 1.2 × 10⁻⁵ MPa, solved on a bracket; we found that a softening law makes post-yield results mesh dependent (−9.8 %), so a regularised law is needed." Examiners reward this kind of first-hand evidence.

---

## 7. Exam-day tactics and a last-night checklist

**In the hall:**

- **Part B first or last?** It is a separate 1-hour sheet: follow the invigilator. Spend about 25 minutes on the 9-point question.
- **Each answer:** definition → equation → our number → mechanism → limitation. One sketch per long answer (flowchart, FAD, force–displacement, length-scale ladder).
- **Always state the limits** where relevant: not blind; simulations, not experiments; units user-confirmed; nothing validated above 200 °C; post-yield results mesh dependent; G(φ) assumed; CL a bound, not a value.
- **Never overclaim.** λ = 0 (the physics penalty did not help); the control was better; the plain MLP is better on the random split; 100.5 kN is not a strength.
- **"Is it reasonable?"** Check units and orders of magnitude out loud (690 MPa elastic: no; 136 MPa = flow stress: yes; 1.2 × 10⁻⁵ MPa = CSV rounding).

**The night before: can each of you, without notes,**

- [ ] write Equation 1 and the JC-PINN with all constants and definitions;
- [ ] draw the USERMAT flowchart and write g(Δp) = q_tr − 3GΔp − σ_y(p + Δp) = 0, the Newton update with 3G + H, and the consistent tangent;
- [ ] define Et (E_t = EH/(E + H)) and say where it is used;
- [ ] say how porosity enters the FE model (homogenised ρ and G; no explicit pores) and how to improve it (CT mapping, RVE, Gurson);
- [ ] rank the inputs with numbers (strain ≈ T > rate > G > density);
- [ ] explain the mesh study (−0.11 % stiffness, −9.8 % peak, EP ≤ 0.7 %, localisation, regularisation);
- [ ] explain why porosity is only −0.17 % (density only), and −3.38 % with D5 (a lower estimate);
- [ ] derive 35.9 kN and run the FAD worked example (44.80 kN, RF 1.248);
- [ ] quote the headline results: 0.439 MPa test, R² 0.99952, 94.9 % within ±1 MPa, 17× better than Equation 1; control 0.338; MLP 0.143 / 11.90; groups 6.235;
- [ ] answer the five LOCA-type questions with the templates in Section 6.

Full detail for every topic is in `docs/exam-preparation/complete-study-guide.md` (sections 1–63).
