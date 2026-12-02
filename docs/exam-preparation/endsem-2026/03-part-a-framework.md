# Step 4. Part A: a reusable framework for the case study

**For:** Team 8, ME5127 end-semester examination, 3 December 2026.\
**Why:** Part A (25 points, 2 hours) gives a new case study with about 13 pages of reading and then five 5-point questions. Tomorrow's topic will probably be new, but last year's five questions follow a template (see [`01-trend-analysis.md`](01-trend-analysis.md), Section 5). This file gives you the tools to answer any version of them.

**How to use it.**

1. Learn the **length-scale ladder** (Section 1) and the **equation sheet** (Section 2). They are the raw material of every Part A answer.
2. Learn the **five templates** (Section 3).
3. Read the two **worked examples** (Sections 4 and 5) to see the templates filled in.
4. In the exam, spend about 5 minutes reading the case study with the templates in mind, underlining every number (temperatures, rates, stresses, sizes, times). Then about 20 minutes per question.

Everything in this file is **general background** unless it says "our project". Our project numbers come from `report/numbers.json` or the files named.

---

## 1. The length-scale ladder

Materials behaviour is controlled at many scales at once. A multiscale model uses a suitable model at each scale and **passes a small set of numbers up** to the next.

| Scale | Length | Time | Typical model | Governing equation (simple form) | Inputs | Outputs | Passes up to the next scale |
|---|---|---|---|---|---|---|---|
| **Electronic** | 0.1–1 nm | fs–ps | Density functional theory (DFT) | Kohn–Sham equations: find the electron density that minimises the energy E[n] | atom types and positions | energies, forces, elastic constants, defect and migration energies, stacking-fault energy | elastic constants, energy barriers, data to fit interatomic potentials |
| **Atomistic** | 1–100 nm | ps–ns | Molecular dynamics (MD), molecular statics | Newton: mᵢ d²**r**ᵢ/dt² = −∇ᵢU(**r**₁…**r**_N) | interatomic potential, temperature, strain rate | dislocation core and mobility, defect clusters, grain-boundary energy | dislocation mobility laws, obstacle strengths |
| **Dislocation** | 0.1–10 µm | ns–ms | Discrete dislocation dynamics (DD) | Peach–Koehler force **F** = (**σ**·**b**) × **ξ**; mobility v = F/B | mobility, obstacles, initial density | hardening, evolution of dislocation density | critical resolved shear stress, hardening laws (for example Taylor) |
| **Grain / crystal** | 1 µm–1 mm | µs–hours | Crystal plasticity FE (CPFE), phase field | Slip law γ̇^α = γ̇₀\|τ^α/g^α\|^(1/m); phase field ∂φ/∂t = −L δF/δφ | slip systems, CRSS, texture, free energies | grain stresses, texture, phase fractions, microstructure evolution | the response of a representative volume |
| **RVE / homogenisation** | 0.1–10 mm | quasi-static or process time | Representative volume element (RVE) with averaging; ML surrogate | **σ̄** = (1/V)∫**σ** dV, **ε̄** = (1/V)∫**ε** dV | microstructure statistics (grain size, phase fraction, porosity) | effective constitutive law σ̄(ε̄, T, ε̇, …) | a constitutive law (or an ML surrogate) for each integration point |
| **Component** | mm–m | s–years | Finite-element method (FEM) | ∇·**σ** + **b** = 0, with the constitutive law and boundary conditions | geometry, loads, supports, the effective law | stress and strain fields, reactions, deformation, damage, life | design decisions, safety margins |

**Short explanations.**

- **Electronic (DFT).** Solves for the electrons, so it needs no fitted parameters. It is very expensive, so it handles only a few hundred atoms. Use it for things that depend on chemistry: how hydrogen sits in zirconium, how a solute changes the stacking-fault energy.
- **Atomistic (MD).** Moves atoms with Newton's law and an interatomic potential. It shows how one dislocation moves or how a radiation defect forms. Its time step is about a femtosecond, so it reaches only nanoseconds, and the strain rates it can simulate are very high.
- **Dislocation dynamics (DD).** Treats dislocations as lines and follows thousands of them. It explains work hardening and gives laws such as Taylor's τ = αGb√ρ.
- **Grain scale (CP, phase field).** Crystal plasticity treats each grain as an anisotropic crystal with its slip systems; it gives texture and grain-to-grain stress variation. Phase field follows moving boundaries: solidification, phase transformation, hydride or precipitate growth.
- **RVE / homogenisation.** Averages the grain-scale response over a volume that is large enough to be representative, giving an effective law. ML is often used here as a fast surrogate ("scale bridging").
- **Component FEM.** Solves equilibrium for the real part with the effective law at every integration point.

**Two ways to couple the scales.**

- **Sequential (hierarchical):** solve the small scale first, offline; condense it into a law; use the law in the component model. Cheap. Our project works this way.
- **Concurrent (FE²):** solve an RVE at every integration point of the component at every iteration. Accurate for complex histories but very expensive.

---

## 2. A standard governing-equation sheet

| # | Equation | What it is used for |
|---|---|---|
| 1 | **Equilibrium:** ∇·**σ** + **b** = 0 | The governing equation of every structural FE model. |
| 2 | **Hooke's law:** **σ** = **C**:**ε**ᵉ; isotropic: **σ** = 2G**ε**ᵉ + λ tr(**ε**ᵉ)**I**, E = 2G(1 + ν) | Elastic response. |
| 3 | **J2 yield:** f = q − σ_y(ε̄_p) ≤ 0, q = √(3/2 **s**:**s**) | When a ductile metal yields (pressure-insensitive). |
| 4 | **Flow rule:** d**ε**_p = dλ (3/2)**s**/q; hardening H = dσ_y/dε̄_p | Direction and size of plastic flow; H > 0 hardening, H < 0 softening. |
| 5 | **Johnson–Cook:** σ = (A + Bεⁿ)(1 + C ln ε̇*)(1 − T*ᵐ) | Flow stress against strain, rate and temperature (impact, machining, forming). |
| 6 | **Norton (power-law) creep with Arrhenius:** ε̇ = A σⁿ exp(−Q/RT) | Steady-state creep at high temperature (n ≈ 3–8 for dislocation creep). |
| 7 | **Taylor hardening:** τ = αGb√ρ_d (σ = Mτ) | Flow stress from dislocation density. |
| 8 | **Hall–Petch:** σ_y = σ₀ + k_y d^(−1/2) | Strength from grain size. |
| 9 | **Crystal-plasticity slip law:** τ^α = **σ**:(**m**^α ⊗ **n**^α)_sym (Schmid); γ̇^α = γ̇₀\|τ^α/g^α\|^(1/m) sign(τ^α) | Shear rate on each slip system α of a crystal. |
| 10 | **JMAK (Avrami):** f = 1 − exp(−k tⁿ), k = k₀ exp(−Q/RT) | Fraction transformed in a diffusional phase change (nucleation and growth). |
| 11 | **Koistinen–Marburger:** f_m = 1 − exp[−α_KM (M_s − T)] for T < M_s | Fraction of martensite (diffusionless) formed on quenching below M_s. |
| 12 | **Allen–Cahn:** ∂φ/∂t = −L δF/δφ; **Cahn–Hilliard:** ∂c/∂t = ∇·(M∇ δF/δc) | Phase field: non-conserved order parameter (grain or phase boundaries); conserved concentration (spinodal, hydride, precipitate). |
| 13 | **Fourier heat conduction:** ρc_p ∂T/∂t = ∇·(k∇T) + q̇ | Temperature field (welding, LPBF, LOCA heat-up, heat pipes). |
| 14 | **Stress intensity factor:** K_I = Yσ√(πa); fracture when K_I = K_IC | Crack driving force; critical crack size a_c = (1/π)(K_IC/Yσ)². |
| 15 | **Diffusion (Fick + Arrhenius):** ∂c/∂t = ∇·(D∇c), D = D₀ exp(−Q/RT) | Oxygen and hydrogen uptake, solute redistribution. |
| 16 | **Parabolic oxidation:** w² = K_p t, K_p = A exp(−Q/RT) | Oxide-layer growth (for example Zr–steam). |
| 17 | **Orowan:** γ̇ = ρ_m b v | Links plastic strain rate to moving dislocations. |
| 18 | **Paris law:** da/dN = C(ΔK)^m | Fatigue crack growth per cycle. |
| 19 | **Thin cylinder:** σ_θ = Pr/t; **thick cylinder (Lamé):** σ_θ(r) = P r_i²(r_o² + r²)/[r²(r_o² − r_i²)] | Hoop stress in tubes and pressure vessels. |
| 20 | **Gurson (GTN) porous plasticity:** (q/σ_y)² + 2q₁f cosh(3q₂σ_m/2σ_y) − (1 + q₃f²) = 0 | Yield and void growth in a porous metal (pressure-sensitive). |

---

## 3. A template answer for each of the five question types

### Type (i): microstructural features → phenomenon, with length scales, models and governing equations

1. **Name the phenomenon and the failure mode** in one sentence (for example: "LOCA cladding fails by ballooning and burst, then by embrittlement on quench").
2. **List the controlling features**, each with its **length scale**:
   - atoms and solutes (Å–nm): composition, interstitials (O, H), solute drag;
   - point defects and dislocation loops (nm): irradiation;
   - dislocations (nm–µm): density, slip systems;
   - grains (µm): size, shape, texture;
   - phases and precipitates (nm–µm): fractions, morphology;
   - pores, voids, inclusions, oxide layers, hydrides (µm–mm).
3. **For each feature, give the model** at its scale (DFT, MD, DD, CP, phase field, RVE) and **one governing equation** (Section 2).
4. **Say how each reaches the macroscale model:** as an internal variable in the constitutive law (dislocation density, phase fraction, porosity), as a parameter (grain size, texture), or through homogenisation/an ML surrogate.
5. **Draw the ladder** (a vertical chain of boxes with arrows and the passed quantities).
6. **Close** with what is most important for this failure and why.

### Type (ii): must mechanism X be modelled? If so, how within the multiscale framework?

1. **Answer yes or no first**, then justify with numbers from the case study (temperature against the transformation temperature, the time available against the kinetics, the property change it causes).
2. **Explain what X changes:** strength, creep rate, ductility, stiffness, anisotropy, volume.
3. **How to model it:**
   - kinetics: JMAK (diffusional) or Koistinen–Marburger (martensitic), or phase field for morphology;
   - a phase fraction f as a state variable at each integration point;
   - a mixture law for properties, for example σ = (1 − f)σ_α + fσ_β, or CP/RVE homogenisation for the mixture;
   - the extra strains (transformation strain, transformation plasticity).
4. **Where the data come from:** CALPHAD or the phase diagram for equilibrium; dilatometry or in-situ diffraction for kinetics; tests for each phase.
5. **State what happens if you leave it out** (for example under- or over-predicting the creep rate, so the burst time is wrong).

### Type (iii): the multiscale FEM set-up

Use these headings:

1. **Geometry and model type** (2D axisymmetric, plane strain, shell or 3D; symmetry used and why).
2. **Mesh** (element type, size, refinement where localisation or stress concentration is expected; a mesh study).
3. **Boundary conditions** (supports that remove rigid-body motion; symmetry; loads with their time histories: pressure, temperature, displacement).
4. **Multiscale constitutive law** (elasticity; plasticity or creep with internal variables from the lower scales; phase fractions; damage), implemented in a user-material subroutine (UMAT in Abaqus, USERMAT in ANSYS) with a consistent tangent.
5. **Analysis settings** (static or transient; small or large strain; coupled thermal–structural or sequential; time stepping).
6. **Key outputs** (stress and strain fields, peak strain, displacement history, reaction, phase fractions, damage or failure indicator, time and temperature to failure).
7. **Verification and validation** (single-element test; mesh study; comparison with a benchmark test).

### Type (iv): the best ML model for scale bridging, and its minimum performance requirements

1. **What the ML must map:** inputs (T, ε̇ or stress, microstructure variables, history) → outputs (flow stress or creep rate, and their derivatives for the tangent).
2. **Choose a model to suit the data and use:**
   - history dependence → recurrent network (LSTM/GRU) or a state-variable model with a learned evolution law (neural ODE);
   - small data and safety → Gaussian process or a physics-backbone hybrid (a known law × a learned correction), with uncertainty;
   - must run in FE → smooth, fast, differentiable (no tree models).
3. **Minimum performance requirements** (use Section 7): accuracy within the scatter of the data; tested extrapolation (whole conditions held out); physical consistency (signs, monotonicity, positivity, thermodynamics); calibrated uncertainty; speed inside FE; verification against the solver; validation against experiments; locked, reproducible model.
4. **Give numbers** wherever possible (an error target relative to the data scatter, a coverage target for uncertainty, a time per call).

### Type (v): can multiscale modelling prevent the failure? If not, what else?

1. **Answer honestly:** modelling *predicts* and *informs design*; it does not by itself *prevent* an event whose cause is outside the material (a pipe break, a power loss, an overload, a missed inspection).
2. **What modelling can do:** predict margins and time to failure; find the controlling mechanism; guide material, process and design changes; set inspection intervals; support safety cases.
3. **Alternative or complementary measures:** design (redundancy, passive safety, lower stress, better materials); manufacturing control; inspection and monitoring; operating limits; emergency systems.
4. **Conclude** with a "defence in depth" sentence: several independent barriers, with modelling informing each.

---

## 4. Worked example 1: last year's LOCA case study

Everything marked "(paper)" comes from last year's Part A reading (pages 1–14). Everything else is **general background**, with sources named where a specific value is given.

### LOCA Q1. What microstructural features may control the LOCA condition, and how are they accounted for in macroscale LOCA simulations?

**Key idea.** During a LOCA the cladding heats quickly, balloons under its internal pressure, may burst, oxidises in steam and is then quenched. The controlling features are: the hcp α phase and its texture (anisotropic creep); the α → β phase change, which starts at about 830 °C in Zircaloy-4; dissolved oxygen and hydrogen, and the oxide layer; irradiation defects (⟨a⟩ and ⟨c⟩ loops); and the grain structure (cold-worked or recrystallised). Each is modelled at its own scale and passed up as an internal variable or a fitted parameter in the cladding's creep law.

**Explanation.**

1. **The phenomenon.** In a large-break LOCA the coolant pressure falls from about 6.9 MPa to about 0.2 MPa in roughly 40 s (paper, Topic 9). The fuel rod's internal pressure is then no longer balanced. The cladding heats at 5–100 °C/s (paper, Topic 3) and creeps outward ("ballooning"), and it may burst. On reflooding it is quenched; oxygen and hydrogen picked up at high temperature can make it brittle.
2. **Features, scales, models and equations.**

| Feature (paper topic) | Length scale | Model | Governing equation | Passed up as |
|---|---|---|---|---|
| hcp α crystal: prismatic, basal, pyramidal ⟨a⟩ and ⟨c+a⟩ slip, twinning (Topic 8); texture from tube rolling | grains 5–50 µm (paper Topic 7 micrographs: 20 and 50 µm scale bars) | crystal plasticity (CPFE or VPSC) | γ̇^α = γ̇₀\|τ^α/g^α\|^(1/m) | anisotropic creep or yield parameters (hoop vs axial) |
| β phase (bcc, {110}, {112}, {123}⟨111⟩ slip), which starts to form at about 830 °C in Zircaloy-4 (Topic 8); allotriomorphs at α boundaries and plates inside grains (Topic 7) | µm | phase field; JMAK kinetics | ∂φ/∂t = −L δF/δφ; f = 1 − exp(−ktⁿ) | phase fraction f_β(T, t) |
| Dissolved oxygen (α stabiliser) and oxide layer; hydrogen pick-up and hydrides (Topics 2, 3, 4) | nm (solutes) to µm (oxide, hydrides) | DFT (solution and migration energies); diffusion; oxidation kinetics | D = D₀e^(−Q/RT); w² = K_p t | oxide thickness, O and H content → embrittlement criterion |
| Irradiation defects: ⟨a⟩ and ⟨c⟩ dislocation loops (Topic 3) | nm | MD and DD | Taylor τ = αGb√ρ | irradiation-hardening term in the flow and creep laws |
| Dislocations and solutes during creep: primary vs steady state, solute effects (Topic 10) | nm–µm | DD; physics-based creep model | Orowan γ̇ = ρ_m b v; Norton ε̇ = Aσⁿe^(−Q/RT) | creep law with internal variables (dislocation density) |
| Grain structure: cold-worked elongated vs recrystallised equiaxed grains (Topic 7) | µm | CPFE RVE | Hall–Petch; Taylor | initial strength and anisotropy |

3. **How they reach the macroscale.** In the macroscale FE model (Topic 10: 2D axisymmetric tube) each integration point carries a creep law of the form ε̇ = f(σ, T, f_β, C_O, C_H, ρ_d, texture). The lower-scale models give the form and the parameters; ML can act as a fast surrogate for that law (Q4).
4. **Why it matters (paper, Topic 10).** The physics-based creep model and the simplified power law give similar burst behaviour at 6 and 10 MPa. At 14 MPa, however, the physics-based model bursts much earlier (at about 823 K, 200 s). The paper attributes this to primary creep and core diffusion. So the microstructural state, not only σ and T, controls the burst.

**Worked number.** At the outer surface of a thick tube (Lamé), σ_θ = 2P r_i²/(r_o² − r_i²). With r_i = 4.65 mm and r_o = 5.375 mm (paper, Topic 10): at P = 6 MPa, σ_θ = 2 × 6 × 4.65²/(5.375² − 4.65²) = **35.7 MPa**; at 10 and 14 MPa, **59.5** and **83.3 MPa**. These match the plateaus of the paper's hoop-stress plots (about 36, 61 and 85 MPa). The thin-wall formula Pr/t would give 41.5 MPa at 6 MPa.

**Exam answer: write this** (5 points, about 250 words).
LOCA cladding fails by ballooning and burst during heat-up, then possibly by embrittlement on quench. Controlling features, from small to large scale:
1. Dissolved O and H, and the oxide layer (nm–µm): DFT for solution and migration energies; diffusion D = D₀e^(−Q/RT) and parabolic oxidation w² = K_p t → O/H content and oxide thickness (embrittlement).
2. Irradiation loops ⟨a⟩, ⟨c⟩ (nm): MD/DD; Taylor τ = αGb√ρ → irradiation hardening term.
3. Dislocations and solutes in creep (nm–µm): DD and a physics-based creep law (Orowan γ̇ = ρ_m b v; primary vs steady-state creep) → internal-variable creep law.
4. hcp α slip and texture (5–50 µm grains): crystal plasticity, γ̇^α = γ̇₀|τ^α/g^α|^(1/m) → anisotropic creep (hoop vs axial).
5. α → β transformation, starting at ~830 °C in Zircaloy-4 (µm): phase field / JMAK → β fraction f_β(T, t).
6. Grain structure (cold-worked vs recrystallised): CP RVE → initial strength and anisotropy.
In the macroscale (2D axisymmetric) FE model each integration point uses ε̇ = f(σ, T, f_β, C_O, C_H, ρ_d, texture), built sequentially from these scales or as an ML surrogate. The paper's 14 MPa case shows why: the physics-based model bursts much earlier than a simple power law because of primary creep.

### LOCA Q2. Is it necessary to account for phase transformation during LOCA simulations? If so, how?

**Key idea.** Yes. The cladding heats beyond the β-transus at 5–100 °C/s (paper), into the α + β and β ranges, where bcc β creeps much faster than hcp α and the mixture's behaviour changes. On quench, β transforms back to Widmanstätten α, with oxygen-stabilised α nearby, which changes ductility. Ignoring the transformation gets the creep rate, and so the ballooning and burst time, wrong.

**Explanation.**

1. **The evidence in the paper.** In Zircaloy-4 the transformation to β starts at about 830 °C in equilibrium (Topic 8). After a β cycle the cladding contains oxide, primary α (equiaxed, oxygen-stabilised) and secondary α (Widmanstätten) from β → α (Topic 3). The Zr–Nb diagram shows α + β, a 610 °C monotectoid and martensite-start lines M_s(α′) and M_s(ω) (Topic 6). Heating is fast (5–100 °C/s), so equilibrium may not be reached: the transformation temperatures shift with heating rate.
2. **The equations.**
   - Diffusional α ↔ β during heating: JMAK, f_β = 1 − exp(−k tⁿ), k = k₀e^(−Q/RT); for changing temperature, sum small isothermal steps (the additivity rule) or use a rate form such as df/dt = (f_eq(T) − f)/τ(T).
   - Martensitic β → α′ on fast quench (where the alloy allows it): Koistinen–Marburger, f_m = 1 − exp[−α_KM(M_s − T)].
   - Creep of the mixture: ε̇ = (1 − f_β)ε̇_α + f_β ε̇_β (a simple iso-stress mixture rule), or a CP/RVE homogenisation.
   - Transformation strain (volume change) and transformation plasticity, added to the total strain.
3. **How within the multiscale framework.**
   1. Equilibrium phase fractions from the phase diagram or CALPHAD (thermodynamic databases).
   2. Kinetics from dilatometry or in-situ diffraction; phase field (Allen–Cahn) for the morphology of allotriomorphs and plates (Topic 7).
   3. Creep laws for α and β separately (tests, or CP for α's slip systems and bcc slip for β).
   4. In the FE: f_β as a state variable at each integration point, updated from T(t); the creep law uses f_β; oxygen content raises the transus locally.
   5. ML option: a surrogate f_β(T history, heating rate, O content) trained on phase-field or dilatometry data.
4. **What happens if it is ignored.** The paper says ENIGMA lacks phase change at high temperature (Topic 5) and that this needed enhancement; a single-phase creep law would mis-predict ballooning and burst.

**Exam answer: write this** (about 220 words).
Yes. During LOCA the cladding heats at 5–100 °C/s beyond the β-transus (β first appears at about 830 °C in Zircaloy-4) and is quenched on reflood. After a β cycle it contains oxide, oxygen-stabilised primary α and Widmanstätten secondary α. hcp α and bcc β have different slip systems and very different creep rates. So the phase mix controls ballooning and burst, and the quenched structure controls ductility. How:
1. Equilibrium fractions from the phase diagram / CALPHAD; transus raised by oxygen.
2. Kinetics: JMAK f_β = 1 − exp(−ktⁿ) with the additivity rule for fast heating; Koistinen–Marburger f = 1 − exp[−α(M_s − T)] for any martensitic product on quench; phase field for morphology.
3. Separate creep laws for α and β (from tests or CP), combined by a mixture rule ε̇ = (1 − f_β)ε̇_α + f_β ε̇_β or an RVE.
4. In the FE UMAT/USERMAT: f_β as a state variable updated from T(t), plus transformation strain.
5. Validate the phase fraction against dilatometry and the burst against REBEKA-type tests.
Without it, a single-phase power law cannot capture the change in creep rate, as the paper notes for ENIGMA.

### LOCA Q3. Detail the multiscale FEM simulation for LOCA: geometry, boundary conditions, constitutive law and key outputs.

**Key idea.** Model the cladding tube as a 2D axisymmetric body, as in the paper's REBEKA-type simulation: Zircaloy-4, 9.3 mm inner and 10.75 mm outer diameter, 200 mm long, with end caps. Load it with internal pressure and a temperature history that has a small bump at mid-length to start localisation. Use a multiscale creep law in a user subroutine. Extract hoop stress and strain, wall thinning, phase fraction, oxide thickness and the time and temperature of burst.

**Explanation.**

1. **Geometry and model type.** 2D axisymmetric (radial symmetry, paper Topic 10) saves a 3D model; a tube 200 mm long, wall 0.725 mm; spherical end caps to avoid stress concentration at the ends.
2. **Mesh.** Four elements across the wall; denser near mid-length where ballooning is expected; 300,000 elements (paper). A mesh study is needed because localisation and burst are mesh sensitive.
3. **Boundary conditions.**
   - Mechanical: fixed at the top of the upper cap; the bottom of the cap free to move only radially (paper).
   - Pressure P on the inner surface (6, 10 or 14 MPa in the paper; in a real LOCA, the rod internal pressure against the falling coolant pressure from the system code).
   - Thermal: T(t) ramp (1 K/s from 573 K in the paper; in a real LOCA, the clad temperature from a thermal-hydraulic code, for example the paper's Topic 9 histories); a 1 % temperature bump at mid-length to make burst occur there.
4. **Multiscale constitutive law** (in a UMAT/USERMAT):
   - elasticity E(T), ν, and thermal expansion;
   - creep ε̇ = f(σ_eff, T, f_β, C_O, C_H, ρ_d, texture) from Q1–Q2, anisotropic (Hill-type) for textured α;
   - phase fraction f_β from kinetics;
   - oxidation of the outer surface, which reduces the load-bearing wall;
   - a burst criterion: a critical hoop strain or stress, or a sharp rise in hoop stress (the paper's indicator).
5. **Analysis.** Transient, large strain (ballooning strains are large), sequentially coupled thermal → mechanical.
6. **Key outputs.**
   - hoop stress and hoop strain history at the outer surface at mid-length (the paper's plot);
   - radial displacement and wall thinning (ballooning profile);
   - time, temperature and pressure at burst; burst opening;
   - β fraction, oxide thickness and O/H content (embrittlement after quench);
   - flow-area blockage from ballooning (affects coolability).

**Worked number.** The model's initial hoop stress at the outer surface is set by Lamé: 35.7, 59.5 and 83.3 MPa at 6, 10 and 14 MPa (Section 4, Q1). At 1 K/s from 573 K, reaching 823 K takes 250 s.

**Exam answer: write this** (about 260 words).
*Geometry:* 2D axisymmetric Zircaloy-4 tube, ID 9.3 mm, OD 10.75 mm (wall 0.725 mm), 200 mm long, spherical end caps; 4 elements through the wall, refined at mid-length (paper: 300,000 elements); mesh study for localisation.
*Boundary conditions:* top of the upper cap fixed; bottom free radially; internal pressure P (6–14 MPa, or the rod pressure against the falling coolant pressure); temperature history T(t) from a thermal-hydraulic system code (paper: ramp 1 K/s from 573 K) with a 1 % bump at mid-length to localise the burst.
*Constitutive law (UMAT/USERMAT):* elasticity E(T); thermal expansion; anisotropic creep ε̇ = f(σ, T, f_β, C_O, C_H, ρ_d) built from the lower scales (CP for α texture, DD/physics-based creep with primary and steady stages, JMAK for f_β, oxidation kinetics w² = K_p t); consistent tangent; burst criterion (critical hoop strain, or hoop stress rising sharply).
*Analysis:* transient, large strain, sequential thermal–mechanical.
*Outputs:* outer-surface hoop stress and strain at mid-length vs time and temperature; radial displacement and wall thinning; burst time, temperature and pressure; β fraction; oxide thickness and O/H uptake (quench embrittlement); flow blockage.
*Check:* initial hoop stress (Lamé) 35.7 MPa at 6 MPa matches the paper's plateau; validate burst against REBEKA tests.

### LOCA Q4. If ML is used for scale bridging to simulate LOCA, what is the best ML model, and what are its minimum performance requirements?

**Key idea.** The best choice is a **physics-informed, history-aware surrogate for the creep law**. Its backbone is a known creep law (Norton–Arrhenius with phase mixing). A recurrent or state-variable network adds a learned correction that tracks primary creep. Its inputs are temperature, stress, phase fraction, O/H content, irradiation dose and texture, and it reports its uncertainty. Its minimum requirements: accuracy within experimental scatter, proven extrapolation to unseen pressures and heating rates, physical consistency, calibrated uncertainty, speed inside 300,000 elements, verification and validation against burst tests.

**Explanation.**

1. **Why history-aware.** The paper shows that at 14 MPa the burst comes early because of primary creep (Topic 10): the response depends on history, not only on the current σ and T. A plain feed-forward map σ, T → ε̇ cannot represent this. A recurrent network (LSTM/GRU) or a learned evolution law for internal variables (neural ODE) can.
2. **Why a physics backbone.** Nuclear safety needs predictions at conditions that are hard to test. A backbone such as ε̇ = Aσⁿe^(−Q/RT) gives the right trends where data are thin. Our project shows the trade-off: Equation 1 gave interpretability, while a plain network fitted better on interpolation.
3. **Why uncertainty.** A Gaussian process, Bayesian network or ensemble with calibration, so that the FE model can report a burst-time band, not one number.
4. **Minimum performance requirements** (suggested targets, to be fixed with the regulator; not standards from the paper):

| Requirement | What to show |
|---|---|
| Accuracy | creep-rate and burst-time errors within the scatter of repeat tests; report mean, median and worst case |
| Extrapolation | hold out whole conditions: train on 6 and 10 MPa, test on 14 MPa; hold out a heating rate; error must stay within the stated band |
| Physical consistency | creep rate positive and increasing with σ and T; correct β-fraction limits (0–1); no wrong-sign derivatives anywhere in the input box |
| Uncertainty | prediction intervals with checked coverage (for example 95 % of held-out tests inside the 95 % band) |
| Speed | fast enough for every integration point of a 300,000-element transient model (microseconds per call); smooth derivative for the tangent |
| Verification | the subroutine reproduces the trained model; single-element tests |
| Validation | burst temperature, time and strain against REBEKA-type tests (paper) |
| Traceability | locked, versioned model; data provenance; documented validity range with flags outside it |

**Exam answer: write this** (about 230 words).
Best model: a hybrid, history-aware surrogate for the cladding creep law, physics backbone ε̇ = Aσⁿe^(−Q/RT) with phase mixing, times a learned correction from a recurrent (LSTM/GRU) or neural-ODE state-variable network. Inputs: σ, T, heating rate, f_β, O and H content, irradiation dose, texture. History-aware because the paper's 14 MPa case bursts early due to primary creep; physics backbone because LOCA conditions are hard to test; uncertainty (GP, Bayesian NN or calibrated ensemble) because the decision is safety-critical.
Minimum requirements:
1. Accuracy within experimental scatter for creep rate and burst time (mean, median and worst case).
2. Extrapolation tested by holding out whole conditions (for example train 6 and 10 MPa, test 14 MPa).
3. Physical consistency: ε̇ > 0, increasing with σ and T; 0 ≤ f_β ≤ 1; sign checks over the whole input range.
4. Calibrated uncertainty with checked coverage.
5. Fast and differentiable enough for a UMAT/USERMAT in a 300,000-element transient model, with a consistent tangent.
6. Verified against the trained model; validated against REBEKA-type burst tests.
7. Locked, versioned and flagged outside its validity range.

### LOCA Q5. Can LOCA be avoided with the help of multiscale material modelling? If so, how? If not, propose an alternative.

**Key idea.** No, not by modelling alone. A LOCA starts with a pipe break or a loss of cooling (at Fukushima, a loss of power to the coolant pumps, paper Topic 4), which is outside the cladding material. Multiscale modelling can reduce the *consequences*: better cladding and accident-tolerant designs, accurate safety margins, and better emergency-cooling timing. Avoiding LOCA needs engineering measures: defence in depth, redundant and passive cooling, devices such as the RFRD, inspection, and materials that produce less hydrogen.

**Explanation.**

1. **What modelling cannot do.** It cannot stop a pipe from breaking or the power from failing. The three barriers (cladding, primary circuit, containment; paper Topic 5) exist because events happen anyway.
2. **What modelling can do.**
   - Predict ballooning, burst, oxidation and embrittlement, so emergency-cooling criteria and margins are set correctly (Background: US 10 CFR 50.46(b) limits peak cladding temperature to 1204 °C (2200 °F) and oxidation to 17 % of the wall).
   - Design better cladding: alloys with slower creep and oxidation (for example Nb-containing M5 or ZIRLO, paper Topic 6), coatings, or accident-tolerant fuel claddings (Background: Cr-coated zirconium, FeCrAl, SiC composites).
   - Reduce hydrogen: the Fukushima explosions came from Zr–steam oxidation (paper Topic 4); Background: Zr + 2H₂O → ZrO₂ + 2H₂, which is exothermic.
   - Improve the fuel-performance code: add creep, oxidation, hydriding, phase change and failure, which the paper says ENIGMA needed (Topic 5).
3. **Alternatives.**
   - Redundant and diverse emergency core cooling, with independent power, and passive systems that work without power.
   - Devices that keep water in the core: the paper's RFRD keeps the cladding up to about 230 K cooler after blowdown (paper Topic 9: ΔT curve, read from the figure).
   - Leak-before-break design and in-service inspection of primary piping.
   - Hydrogen management in containment (recombiners).
   - Operator procedures and training.

**Worked number.** From the paper's Topic 9 plot (values read from the figure): without the RFRD the cladding reaches about 640 K at about 80 s; with it, about 470 K. That is a difference of about 170 K at that time, and the ΔT curve peaks near 230 K.

**Exam answer: write this** (about 220 words).
No: a LOCA starts outside the material (a pipe break or loss of cooling; at Fukushima, a loss of power to the coolant pumps). Modelling cannot prevent the initiating event. But multiscale modelling can reduce the consequences and support prevention:
1. Predict ballooning, burst, oxidation and quench embrittlement accurately, so emergency-cooling criteria and margins are set with confidence.
2. Design better claddings: slower creep and oxidation (Nb alloys such as M5, ZIRLO), coatings and accident-tolerant claddings that produce less hydrogen (the Fukushima explosions came from Zr–steam oxidation).
3. Improve codes such as ENIGMA by adding creep, oxidation, hydriding, phase change and failure.
Alternative measures (defence in depth):
- redundant, diverse and passive emergency core cooling with independent power;
- devices that keep water in the core, such as the RFRD, which kept the cladding up to about 230 K cooler in the paper's data;
- leak-before-break design and inspection of primary piping;
- hydrogen recombiners in containment; operator procedures.
Conclusion: modelling informs every barrier, but avoiding LOCA needs engineering and operational measures.

---

## 5. Worked example 2: our own domain (porous LPBF AlSi10Mg in an aircraft bracket)

Project numbers are from `report/numbers.json` and the files named in [`02-part-b-question-bank.md`](02-part-b-question-bank.md).

### Q(i). Which microstructural features control the bracket's behaviour, and how are they included?

**Answer.**
- **Features and scales (Background for LPBF):** gas and keyhole pores (round, µm–100 µm); lack-of-fusion voids (irregular, between layers); the fine cellular Al–Si structure from rapid solidification (sub-µm); melt-pool boundaries and columnar grains along the build direction (µm–mm); residual stress; surface roughness.
- **Models:** CT scanning for pore statistics; RVE FE with explicit pores (µm–mm); crystal plasticity for the Al cells; phase field for solidification; homogenisation (Voigt/Mackenzie for stiffness, GTN for void growth).
- **How we included them (our project):** homogenised. Porosity enters through density, φ = 1 − ρ/2700, and the shear modulus G, as inputs to the JC-PINN flow stress, which runs in an ANSYS USERMAT at every integration point. The supplied RVE-type simulations gave 73 curves; density alone changed stress by 0.34 % (numbers.json: PorData); G coupled by the Voigt rule changed the bracket peak by −3.38 % (numbers.json: GphiPeakChangePct).
- **Equations:** φ = 1 − ρ/ρ₀; G = G₀(1 − φ); σ_JC = [A − Bεⁿ][1 + C ln ε̇*][1 − T*ᵐ][G/G₀]^q[1 − φ]^r; σ̂ = σ_JC·exp(δ).

### Q(ii). Must damage from pore growth (or anisotropy) be modelled?

**Answer.**
- **For stiffness and first yield:** effective properties are enough, because pores are much smaller than the bracket (µm against 230 mm).
- **For strength after yield, fracture and fatigue: yes.** Failure starts at the largest pore, and pores grow under tension and high triaxiality. Our J2 law cannot represent that (it is pressure-insensitive).
- **How:** a GTN porous-plasticity law with void fraction f as a state variable; the largest pore (from CT) as an initial flaw in a failure assessment; anisotropy from orientation-dependent tests (published K_IC varies 35.9–49.8 MPa√m with orientation; report p. 24).
- **Our project:** we did a static check with a 2D crack at the R10 fillet and the BS 7910 FAD: CL > 30 mm at the 35.9 kN limit load (numbers.json: ClCrackMax, ClLimitkN); no fatigue.

### Q(iii). The multiscale FEM set-up

**Answer (our project).**
- **Geometry:** the full 3D wing-rib bracket, a 40 mm extrusion about 231.5 × 230 mm (report p. 11); no symmetry plane (Q14).
- **Mesh:** 7,304 quadratic SOLID186 elements of about 5 mm (hexahedra plus 64 wedges); a 2 × 2 × 2 refinement for the mesh study (numbers.json: MeshElemCoarse, MeshElemFine).
- **BCs:** both mounting faces fixed; UY = +2 mm on the upper half of the Ø10 mm bore (the pin pushes); displacement control (report p. 11).
- **Constitutive law:** ANSYS USERMAT: J2 radial return, flow stress = JC-PINN (Equation 1 × exp(δ), 5 members), elasticity from G and ν = 0.33, consistent tangent; verified to 1.2e-5 MPa in MAPDL 2024 R1 (numbers.json: SeMaxDiff).
- **Analysis:** static, small strain, one condition (100 °C, 10⁻⁴ s⁻¹), φ = 0, 4, 7.85 %.
- **Outputs:** reaction–displacement curve (peak 100.5 kN), stress and EQPS fields, flagged elements, first-yield load at the R10 fillet (35.9 kN); then a 2D PLANE183 crack model for K_I and the collapse load.
- **Checks:** single-element test; stiffness ratio 0.852; mesh study (peak −9.8 %, so post-yield forces are mesh dependent).

### Q(iv). The best ML model for scale bridging and its minimum requirements

**Answer.** A physics-backbone hybrid, as we built: σ̂ = σ_JC·exp(δ), a 5–16–16–1 tanh network, five members. It is smooth and differentiable (for the consistent tangent), fast (385 parameters per member), and starts from a named law. Minimum requirements and how we met them are in Section 7. Honest point: the same network without Equation 1 was more accurate (0.338 against 0.439 MPa; numbers.json: CtrlTest, TestMean), so the backbone gave interpretability rather than accuracy. For a safety-critical bracket we would add calibrated uncertainty (for example a Gaussian process with Equation 1 as its mean) and experimental validation.

### Q(v). Can multiscale modelling prevent bracket failure?

**Answer.** Not by itself. Failure depends on the actual pores in each printed part, the real flight loads and the inspection regime. Modelling can set the limit load, the critical flaw length and how porosity changes them, and can guide process and design changes. Prevention needs:
- process control of the LPBF parameters, to avoid lack-of-fusion and keyhole pores;
- CT inspection with an accept/reject rule based on the largest pore;
- post-processing (Background: hot isostatic pressing closes internal pores; machining removes rough surfaces);
- proof testing;
- damage-tolerant design, with inspection intervals from a fatigue crack-growth analysis (Paris law);
- validation tests. Our CL check is a static bound at a capability-based load, not an airworthiness criterion.

---

## 6. Short adaptation notes for other themes

### Welding and the heat-affected zone (HAZ)
- **Features:** fusion zone (cast, columnar grains), HAZ (grain growth, phase changes, softened or hardened), base metal; residual stress; defects (porosity, lack of fusion, cracks).
- **Models:** Fourier heat conduction with a moving heat source (Goldak double-ellipsoid, Background); phase transformation (JMAK, Koistinen–Marburger in steels); thermo-elastic-plastic FE for residual stress; Hall–Petch for HAZ grain growth.
- **FE set-up:** sequential thermal → metallurgical → mechanical; graded properties by zone (assign by peak temperature); refine at the HAZ.
- **Trap (last year's Team 1):** uniform stress in a welded plate means the HAZ properties or residual stresses were not represented, or the contour saturated at yield.

### Grain-size effects
- **Equations:** Hall–Petch σ_y = σ₀ + k_y d^(−1/2); inverse Hall–Petch below about 10–20 nm (Background: grain-boundary sliding).
- **Models:** CP RVEs with different grain sizes; grain size as an input of the ML law (exponent ≈ −0.5 if physical).
- **Trap (last year's Teams 2 and 4):** a fitted exponent far from −0.5, or strength rising with grain size, violates Hall–Petch; check signs and exponents.

### Dislocation density
- **Equations:** Taylor σ = MαGb√ρ_d; Orowan γ̇ = ρ_m b v; Kocks–Mecking evolution dρ/dε = k₁√ρ − k₂ρ (storage minus recovery; Background).
- **Models:** DD for hardening; CP with dislocation-density-based hardening; ρ_d as an internal state variable in the UMAT/USERMAT.
- **Trap (last year's Team 11):** an ML exponent on ρ_d of 0.02 is far from Taylor's 0.5.

### Heat pipes
- **Physics:** evaporation, vapour flow, condensation, capillary return in a wick; thermal conductivity of the envelope (copper) and the wick.
- **Models:** Fourier conduction coupled to fluid flow; porous wick (Darcy flow); grain size affects strength and, through boundary scattering of electrons, slightly lowers conductivity (Background).
- **Trap (last year's Team 3):** claiming thermal efficiency without a temperature field; always say how temperature enters.

### Pressure vessels and gas cylinders
- **Equations:** thin wall σ_θ = Pr/t, σ_z = Pr/2t; thick wall (Lamé); von Mises or Tresca yield; burst pressure; fracture K_I = Yσ√(πa); leak-before-break (a through-wall crack is stable: a_c > t).
- **Models:** axisymmetric FE with symmetry; fatigue under pressure cycles (Paris law); hydrogen embrittlement for hydrogen cylinders.
- **Trap (last year's Team 7):** "finer grains enhance toughness" needs the mechanism (crack deflection, lower ductile–brittle transition in steels) and evidence.

---

## 7. The ML requirements checklist for safety-critical use

Use this list for any "minimum performance requirements" question. Each item has our project as the example.

| Requirement | What it means | How to show it | Our project (source) |
|---|---|---|---|
| **1. Accuracy against data scatter** | The error must be small compared with the scatter of the data and the effect being studied | per-case RMSE (mean, median, worst), R², % of points within a tolerance, bias | mean curve RMSE 0.439 MPa, median 0.395, worst 0.841; R² = 0.99952; 94.9 % of points within ±1 MPa; bias +0.009 MPa (numbers.json: TestMean, TestMedian, TestWorst, TestRsq, TestWithinOne, TestBias). The scatter of the supplied simulations is not known (single runs). |
| **2. Extrapolation tests** | Performance at conditions not seen in training | hold out whole groups (a temperature/rate pair, a pressure, a heating rate), not random points | 9 temperature/rate group hold-outs: 6.235 MPa (plain MLP 11.90) (numbers.json: SelGroups, SingleGroups). Not independent: used in selection. Nothing above 200 °C. |
| **3. Physical consistency** | Correct signs, monotonic trends, positive stress, bounded outputs | sign checks of the derivatives over the whole input box; bounded constants; positive-by-construction outputs | exp(δ) keeps stress positive; C, q, r ≥ 0; 0 % wrong signs at 2,579 points in 30–200 °C; 2.5 % wrong density sign at 200–300 °C (report p. 19; `docs/spec.md` §8). |
| **4. Uncertainty quantification** | A stated, calibrated confidence for each prediction | GP variance, Bayesian NN, ensembles calibrated by conformal prediction; propagate input uncertainty | 5-member ensemble spread 0.104 MPa (numbers.json: SpreadMean), which is not calibrated (the test error is about 4 times larger); toughness treated as a band, 36–50 MPa√m. |
| **5. Speed inside FE** | Fast enough for every integration point and iteration; smooth derivative for the tangent | time per call; analytic derivative | 385 parameters per member, analytic slope in Fortran; the 7,304-element bracket solved in 46 s (`mesh_uy_2026-11-18/README.md`). |
| **6. Verification against the solver** | The implemented code equals the trained model | offline comparison; derivative checks; single-element test in the FE solver | Fortran vs Python 2e-15; slope 3e-9; tangent 1e-10; MAPDL single element 1.2e-5 MPa over 240 substeps (numbers.json: VerStressErr, VerSlopeErr, VerTangentErr, SeMaxDiff). |
| **7. Validation against experiments** | The model agrees with reality | coupon tests at the conditions of use; a component test | **none**: the data are simulations; units user-confirmed with no generator documentation; nothing experimentally validated. |
| **8. Honest protocol and traceability** | The test score is not biased by selection; the model can be reproduced | split by case or group; select on training data only; lock with a hash before testing; disclose; flag use outside the validity range | 36/37 split by case; balanced score on training only; SHA-256 lock before the test was read; "not a blind test" disclosed; USERMAT flags 1, 2 and 4 for out-of-range use. |
| **9. Mesh-independent use in FE** | Results that do not change with the mesh | mesh study; regularisation for softening laws | **not met after yield**: halving the elements lowered the peak by 9.8 % (numbers.json: BrMeshPeakChangePct); regularisation is future work. |

**Summary for the exam.** A safety-critical ML law must be accurate within the data scatter, tested on held-out conditions, physically consistent and uncertainty-aware. It must be fast and differentiable in FE, verified against the solver and validated against experiments. It must also be locked, traceable and mesh-independent in use. Our JC-PINN meets items 1–6 and 8 in part or in full, but not validation (7) or mesh independence (9).
