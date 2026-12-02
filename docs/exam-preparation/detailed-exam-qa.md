# Detailed exam Q&A: our project explained step by step

**Team 8 · ME5127 · prepared 2 December 2026**

This is the detailed companion to the [simple exam Q&A](simple-exam-qa.md). It has the **same 52 questions in the same order** (most likely first, following the sample paper's trend) and the **same numbers**. The simple version gives each answer "in short". Here every answer explains the idea from the beginning: what the concept is, why it works the way it does, how it appears in our project, and what to be careful about.

**How each answer is laid out**

- **Short answer:** one or two sentences you can write first in the exam.
- **Explanation:** the concept in plain words, step by step, with the equations you may be asked to write.
- **In our project:** what we actually did, with our numbers.
- **Careful:** the limit or trap that examiners like to test (where there is one).

Textbook background (general theory, not our results) is marked **Background**. Every project number comes from our saved results (`report/numbers.json`, the locked run and the bracket and crack result folders), as checked in the [complete study guide](complete-study-guide.md). A few examples are marked **illustration**: they use round numbers to show how a method works and are not project results.

**How to use it in the exam.** For a 4-point question, write the short answer and three or four of the points below it. For a 9-point question, write the short answer, explain the concept (with one equation or a sketch), give our numbers, and end with one limitation.

> **A word about names:** the exam may say **UMAT**. That is Abaqus's name. We used **ANSYS**, where the same thing is called **USERMAT**. If a question says UMAT, write: *"In our project it is an ANSYS USERMAT, the ANSYS version of a UMAT."* The pieces map one to one: Abaqus `DDSDDE` (Jacobian) = ANSYS `dsdePl`; `STATEV` (state variables) = `ustatev`; `PROPS` (material constants) = `prop`; `PNEWDT` (ask for a smaller step) = `keycut`. The order of the shear components differs (ANSYS: 11, 22, 33, 12, 23, 13).

**Symbols used throughout**

| Symbol | Meaning | Our value or range |
|---|---|---|
| σ, σ~y~ | stress; yield (flow) stress | MPa |
| ε, ε~p~ (or p) | strain; equivalent plastic strain | E11 from 0.0002 to 0.0999 in the data |
| E, G, ν | Young's modulus, shear modulus, Poisson's ratio; E = 2G(1 + ν) | study point G = 24541 MPa, ν = 0.33 (assumed), E = 65,279 MPa |
| H | plastic (hardening) modulus, dσ~y~/dε~p~ | negative for us (softening) |
| T, ε̇ | temperature, strain rate | 30–200 °C (data); 10⁻⁵ to 10⁻³ s⁻¹ |
| ρ, φ | density, porosity; φ = 1 − ρ/2700 | 0, 3, 7.85 % in the data; study point 4 % (ρ = 2592 kg/m³) |

---

# Part 1. The user material (USERMAT): every team got a question on this

## Q1. What is a USERMAT, and why did we need one?

**Short answer:** a USERMAT is a Fortran subroutine, written by the user, that replaces ANSYS's built-in material law. ANSYS has no material card for a neural-network model, so we wrote one (generated automatically from the locked model) to make ANSYS use the JC-PINN as the material of the bracket.

**Explanation.** A finite-element (FE) program splits every nonlinear analysis into two jobs:

1. **The global job (the structure):** find the displacements for which all forces balance (equilibrium) over the whole part.
2. **The local job (the material):** at each **integration point** (the sampling points inside each element where stresses are calculated), turn the strain into a stress. This is the **constitutive law**.

ANSYS has many built-in laws for the local job: linear elastic, multilinear hardening (MISO), Johnson–Cook and others. None of them is our model, which is Equation 1 multiplied by a correction from five small neural networks. ANSYS's *User Programmable Features* let the user supply the local job as a Fortran subroutine. That subroutine is the **USERMAT** (for 3D solids it is called `usermat3d`).

**What happens in one call.** At every integration point, in every equilibrium iteration, ANSYS calls the USERMAT and gives it:

- the stress at the start of the increment, σ~n~;
- the **strain increment** Δε (how much the material was stretched in this step);
- the **state variables** saved at the last converged step (for us, the plastic strain and the flags);
- the **material constants** we typed in (temperature, strain rate, density, G, ν).

The USERMAT must give back three things:

1. **the new stress** σ~n+1~;
2. **the material Jacobian** ∂Δσ/∂Δε, which tells ANSYS how stiff the material is right now (Q2);
3. **the updated state variables** (Q6).

ANSYS then adds up the forces from all points, checks whether they balance, and either moves to the next load step or iterates again.

*A simple picture:* ANSYS is the structural engineer and the USERMAT is the materials lab it phones thousands of times: "I stretched this tiny piece by this much. What is the stress now, and how stiff is it?"

**In our project.**

- The routine is `umat/jc_pinn_usermat3d.F`. It was **generated by `scripts/write_umat.py` from the locked weights** in `equation.json` (decision U1). Nothing was refitted, so the Fortran *is* our model, not a copy of it fitted again.
- Inside, it is **small-strain J2 (von Mises) plasticity**. The elastic part comes from G and an assumed ν = 0.33. The yield stress at each moment is the locked JC-PINN, evaluated at the current plastic strain with the fixed temperature, rate, density and G.
- It has three internal routines: `JCPRM` (the stress update by return mapping, and the Jacobian), `JCPFLW` (the flow stress, its slope and the range flags) and `JCPSIG` (the five networks and Equation 1, with the exact slope).

**Why we needed it.** A built-in card cannot hold a neural network. We could have typed a table of stress against strain into a built-in card, but a table is only an approximation of the model at one condition. The USERMAT evaluates the model itself, with its exact slope, and flags when it is used outside the data.

**Careful:** name all three outputs (stress, Jacobian, state variables). Examiners often ask specifically about the Jacobian.

## Q2. What is the material Jacobian? How is it calculated and where is it used?

**Short answer:** the material Jacobian is the 6×6 matrix ∂Δσ/∂Δε: how much each stress component changes when each strain component changes a little. We return the elastic stiffness when a step stays elastic, and the **consistent (algorithmic) tangent** of our return mapping when it yields. ANSYS uses it to build the stiffness matrix for its Newton–Raphson equilibrium iterations.

**Explanation: what it is.** In one dimension the Jacobian is simply the **slope of the stress–strain curve**, dσ/dε. In 3D, stress and strain each have six components (σ11, σ22, σ33, σ12, σ23, σ13), and every stress component can depend on every strain component, so the "slope" is a 6×6 table of 36 numbers. ANSYS calls it `dsdePl`; Abaqus calls it `DDSDDE`.

**Where it is used: Newton–Raphson.** ANSYS must find the nodal displacements **d** for which the internal forces balance the external ones:

$$
\mathbf R(\mathbf d)=\mathbf f_{ext}-\mathbf f_{int}(\mathbf d)=\mathbf 0 .
$$

Because plasticity makes stress a nonlinear function of strain, this cannot be solved in one go. Newton–Raphson does it by repeated correction:

1. guess **d** and compute the out-of-balance force **R**;
2. solve $\mathbf K_t\,\Delta\mathbf d=\mathbf R$, where the tangent stiffness $\mathbf K_t=\sum_e\int\mathbf B^{\top}\mathbf C\,\mathbf B\,dV$ is built from the **material Jacobian C** of every integration point (**B** turns nodal displacements into strains);
3. update **d** and repeat until **R** is small.

The Jacobian is the "slope" in Newton's method. *Analogy:* walking down to the lowest point of a valley in fog, the slope under your feet tells you which way to step and how far. With the **exact** slope, Newton's method converges **quadratically**: the error is roughly squared at each iteration (for example 10⁻² → 10⁻⁴ → 10⁻⁸), so a step needs only a few iterations. With a wrong slope it converges slowly or not at all, and ANSYS has to cut the step size.

An important detail: the Jacobian controls **how fast** the solution converges, not **what** it converges to. The converged answer is set by the stress update (Q5), because the out-of-balance force uses the true stresses.

**How it is calculated.**

1. **Elastic step** (the material does not yield): the Jacobian is the isotropic elastic stiffness, Hooke's law $\boldsymbol\sigma=\lambda_L\operatorname{tr}(\boldsymbol\varepsilon)\mathbf I+2G\boldsymbol\varepsilon$. It needs only G and ν. At the study point G = 24541 MPa and ν = 0.33 (assumed; ν is not in the data), so E = 2G(1 + ν) = **65,279 MPa**, the bulk modulus K = 63,999 MPa and the Lamé constant λ~L~ = 47,638 MPa.
2. **Plastic step:** the **consistent tangent**, the exact derivative of our *discrete* return-mapping step (not the textbook "continuum" tangent). For J2 radial return it is

$$
\mathbf C^{alg}=K\,\mathbf I\otimes\mathbf I+2G\theta\,\mathbb I_{dev}+\left(\frac{3GH}{3G+H}-3G\theta\right)\mathbf f\otimes\mathbf f,
\qquad \theta=\frac{\sigma_y}{q^{tr}},\quad \mathbf f=\frac{\mathbf s^{tr}}{q^{tr}} .
$$

In words:

- **K I⊗I:** changes of volume are still purely elastic, because plastic flow does not change volume.
- **2Gθ I~dev~:** the shape-changing stiffness is reduced by θ < 1, because the return mapping scaled the stress back onto the yield surface.
- **The last term:** in the direction the material is flowing (**f**), the stiffness becomes the combined elastic–plastic value 3GH/(3G + H). Our H is negative, so this term is negative: the material gets weaker in that direction (softening).

It includes **H**, the slope of our own flow curve (Q3). As the plastic step becomes very small (θ → 1), it reduces to the continuum elastic–plastic tangent; in a uniaxial test that is the slope E~t~ = EH/(E + H) of Q3.

**Why "consistent"?** ANSYS's equilibrium iterations converge quadratically only if the Jacobian is the exact derivative of the stress that the USERMAT actually returns, that is, of the discrete algorithm with the step's starting state held fixed. The continuum tangent is the derivative of the smooth theory, not of the algorithm, and loses quadratic convergence for finite steps.

**In our project:** the code builds exactly this matrix (variables `EFFG` = Gθ, `EFFLAM` = K − ⅔Gθ, `EFFHRD` = 3GH/(3G + H) − 3Gθ). It was checked against a finite-difference Jacobian (perturb each strain component slightly and recompute the stress) and agreed to about **1 part in 10¹⁰**.

**Careful:** say "consistent (algorithmic) tangent" and give the reason: quadratic convergence of the global Newton–Raphson.

## Q3. What is Et in your USERMAT code?

**Short answer:** E~t~ is the **tangent modulus**, the slope of the uniaxial stress–**total**-strain curve after yield. Our code works with the closely related **plastic modulus H** = dσ~y~/dε~p~, the slope of the yield stress against **plastic** strain. They are linked by E~t~ = EH/(E + H). Our H is negative because our material softens; on average H ≈ −608 MPa at the study point.

**Explanation: where the formula comes from.** After yield, a small increase in total strain is partly elastic and partly plastic:

$$
d\varepsilon=d\varepsilon^{e}+d\varepsilon^{p}=\frac{d\sigma}{E}+\frac{d\sigma}{H}
\quad\Rightarrow\quad
E_t=\frac{d\sigma}{d\varepsilon}=\frac{1}{1/E+1/H}=\frac{EH}{E+H}.
$$

*Picture:* two springs in series, an elastic spring of stiffness E and a "plastic spring" of stiffness H. In series the softer spring dominates. Because E is huge compared with |H|, E~t~ is almost equal to H.

**In our project.**

- Average slope at the study point: the flow stress falls from 136.06 MPa at ε~p~ = 0.0002 to 75.41 MPa at 0.0999, so H ≈ (75.41 − 136.06)/(0.0999 − 0.0002) ≈ **−608 MPa**. With E = 65,279 MPa that gives E~t~ ≈ 65,279 × (−608)/(65,279 − 608) ≈ **−614 MPa**: about 1 % of E in size, and negative.
- The code calculates H **exactly**, by the chain rule through Equation 1 and through both tanh layers of every network:

  $$
  \frac{d\ln\sigma_k}{dp}=\frac{-nBp^{\,n-1}}{A-Bp^{\,n}}+\frac{d\delta_k}{dp},\qquad
  H=\hat\sigma\cdot\frac15\sum_{k=1}^{5}\frac{d\ln\sigma_k}{dp},
  $$

  using tanh′(x) = 1 − tanh²(x). It agrees with a finite-difference check to about 3 × 10⁻⁹. An exact slope is better than "small steps" (finite differences), because there is no step size to choose and no rounding error from subtracting two nearly equal numbers.
- Outside the data's strain range (below 0.0002 and above 0.0999) the flow stress is held flat, so H = 0 there.

**Where H is used.**

1. **Inside the return mapping (Q5):** Newton's method for the plastic strain divides by **3G + H**.
2. **Inside the Jacobian (Q2):** the term 3GH/(3G + H), which ANSYS uses to solve the bracket.

**Careful:** our H is negative, but 3G ≈ 73,600 MPa is far larger than |H|, so 3G + H stays positive and the local equation is well behaved. The negative H still matters globally: it makes the bracket results mesh dependent (Q14, Q16).

## Q4. How did we put the ML model into the USERMAT? (Draw a flowchart.)

**Short answer:** we saved the trained model's numbers, a script wrote them into Fortran, the Fortran was checked against Python and compiled into a library, and ANSYS calls it at every integration point in every iteration.

```text
Locked model (equation.json: 5 copies of Equation 1 + small network)
        ↓  scripts/write_umat.py writes all the numbers into Fortran
USERMAT file (jc_pinn_usermat3d.F)  → checked against Python (2e-15)
        ↓  compiled into a DLL; ANSYS told where it is (ANS_USER_PATH)
ANSYS input: TB,USER (temperature, rate, density, G, ν)
        ↓
At every point, every step, ANSYS calls the USERMAT:
   1. assume the step is elastic → "trial" stress
   2. ask the ML model: what is the yield stress now? (and its slope H)
   3. trial stress below yield?  → yes: keep it (elastic)
                                 → no: pull it back to the yield stress (Q5)
   4. return the new stress, the Jacobian, the plastic strain and flags
        ↓
ANSYS checks that all forces balance; then moves to the next step
```

**Explanation of each box.**

1. **The locked model.** `equation.json` holds the five ensemble members. Each has seven Equation 1 constants and 385 network weights, plus the input-scaling statistics. Its SHA-256 fingerprint was saved before the test (Q46), so we know exactly which numbers went into the Fortran.
2. **Code generation.** `scripts/write_umat.py` reads `equation.json` and writes every number into the Fortran source, filling a template (`umat/templates/jc_pinn_core.f.in`). Generating the code avoids copying hundreds of numbers by hand, which is where mistakes happen.
3. **Offline check.** The Fortran is compiled with gfortran and run by a small driver program, without ANSYS. Its flow stress matches the Python model at 2,000 points to a relative difference of **2 × 10⁻¹⁵** (the limit of double-precision rounding). Its slope and Jacobian are also checked (Q7).
4. **Build for ANSYS.** For MAPDL 2024 R1 the routine was compiled with Intel's ifx compiler into `usermatLib.dll`. ANSYS finds it through the environment variable **`ANS_USER_PATH`**.
5. **Input in ANSYS.** The material is defined with `TB,USER` and seven constants: temperature, strain rate, density, G, ν, a temperature switch and an optional separate elastic G. `TB,STATE` reserves four state variables. At the study point:

```text
TB,USER,1,1,7              ! material 1, 1 temperature, 7 constants
TBTEMP,0
TBDATA,1,100,1.0E-4,2592,24541,0.33,0
TBDATA,7,0
TB,STATE,1,,4              ! 4 state variables
```

6. **The local loop (inside the USERMAT).** Elastic trial, check against the ML yield stress, return mapping if needed, Jacobian (Q2 and Q5).
7. **The global loop (inside ANSYS).** Assemble the forces from all points, check equilibrium, iterate with Newton–Raphson; when converged, save the state variables and go to the next substep. If the USERMAT cannot converge it sets `keycut = 1` and ANSYS retries with a smaller step.

**Careful:** when you draw it, label the **inputs** (old stress, strain increment, old plastic strain, constants) and **outputs** (new stress, Jacobian, new plastic strain, flags), and show the two loops: **local** (one material point) inside **global** (the whole structure).

## Q5. What is return mapping (radial return)?

**Short answer:** first pretend the whole step is elastic. If that "trial" stress comes out **above** the yield stress, pull it back onto the yield surface and count the extra stretch as plastic strain. For von Mises plasticity the pull-back points straight towards the centre of the yield surface, hence "radial".

**Background: the yield surface.** A metal yields when its **von Mises stress** q reaches the yield stress σ~y~. Split the stress into a pressure part (hydrostatic, p~h~ = ⅓ trace σ) and a shape-changing part (the deviator **s** = σ − p~h~**I**). Then

$$
q=\sqrt{\tfrac32\,\mathbf s:\mathbf s},\qquad f=q-\sigma_y(p)\le 0 .
$$

Pressure alone does not make a metal yield, so in principal-stress space the yield surface is a **cylinder** around the hydrostatic axis. Seen from along that axis, it is a **circle**. The stress may lie inside the circle (elastic) or on it (plastic), never outside.

**Explanation: the algorithm, step by step** (old stress σ~n~ and old plastic strain p~n~ fixed):

1. **Elastic trial:** $\boldsymbol\sigma^{tr}=\boldsymbol\sigma_n+\mathbf C^{e}:\Delta\boldsymbol\varepsilon$; compute its von Mises value q^tr^.
2. **Check:** if q^tr^ ≤ σ~y~(p~n~) the step is elastic. Accept the trial stress; return the elastic Jacobian. Done.
3. **Plastic correction:** otherwise, plastic strain flows in the direction normal to the surface, $\Delta\boldsymbol\varepsilon^{p}=\Delta p\,\tfrac32\,\mathbf s^{tr}/q^{tr}$. Removing that strain from the elastic part lowers the deviator by $2G\,\Delta\boldsymbol\varepsilon^{p}$, which lowers the von Mises stress by 2G × (3/2)Δp = **3GΔp**:

   $$
   q_{n+1}=q^{tr}-3G\,\Delta p .
   $$

4. **Consistency:** the new stress must lie exactly on the (new) yield surface, $q_{n+1}=\sigma_y(p_n+\Delta p)$. This gives **one scalar equation** for one unknown, Δp:

   $$
   \boxed{\,g(\Delta p)=q^{tr}-3G\,\Delta p-\sigma_y(p_n+\Delta p)=0\,}
   $$

5. **Solve with Newton's method:** g′ = −(3G + H), so $\Delta p\leftarrow\Delta p+g/(3G+H)$.
6. **Update:** scale the trial deviator by σ~y~/q^tr^ (same direction, smaller size), keep the pressure part unchanged, and set p~n+1~ = p~n~ + Δp.

**Why "radial":** the new deviator is parallel to the trial deviator; only its length shrinks. On the circle picture, the trial point is moved straight back towards the centre until it reaches the circle. **The pressure part is not changed**, because plastic flow in metals does not change volume.

**Illustration (round numbers, not a project result).** At the study point 3G = 3 × 24541 = 73,623 MPa. Suppose the current yield stress is 136 MPa, the trial stress is q^tr^ = 150 MPa and H ≈ −608 MPa. Then Δp ≈ (150 − 136)/(73,623 − 608) ≈ 1.92 × 10⁻⁴. The new stress is 150 − 73,623 × 1.92 × 10⁻⁴ ≈ 135.88 MPa, which equals the new yield stress 136 − 608 × 1.92 × 10⁻⁴ ≈ 135.88 MPa. The stress ends slightly *below* the old yield stress, because the material softened.

**In our project** (routine `JCPRM`):

- the method is **backward Euler** (implicit): it uses the yield stress and flow direction at the *end* of the step. This is stable for any step size, and the result does not depend on how the load is divided (checked: 20 or 1,000 increments differ by about 10⁻¹² MPa);
- Newton's method has a **safety net**: the root is kept inside the interval [0, q^tr^/(3G)], and if a Newton step would leave it (or 3G + H ≤ 0), a bisection step is taken instead;
- converged when |g| ≤ 10⁻¹² σ~y~, with at most 50 iterations;
- if it still fails, the USERMAT sets **`keycut = 1`**, and ANSYS cuts the substep and tries again from the last converged state.

**Careful:** the denominator is **3G + H**, not 2G + H. The 3 comes from 2G × 3/2.

## Q6. What do the saved state variables and "flags" mean?

**Short answer:** the USERMAT keeps four numbers at every integration point: the plastic strain, the current yield stress, a warning flag, and the number of Newton iterations. The flag says when the model is being used outside its data.

**Explanation: why state variables are needed.** Plasticity has **memory**. The yield stress now depends on how much plastic strain has built up so far, and the USERMAT remembers nothing between calls. So it stores what it needs in state variables; ANSYS keeps them for every integration point and hands them back at the next call. They are written to the results file with `OUTRES,SVAR,ALL` (in the ANSYS test, `OUTRES,ALL` alone did not write them).

**Our four state variables.**

| Variable | Meaning | Why we keep it |
|---|---|---|
| SVAR1 | equivalent plastic strain (EQPS), p | the memory of plasticity; the input to the flow curve |
| SVAR2 | current flow stress σ~y~(p), MPa | to see how much each point has softened |
| SVAR3 | range flag | to see where the model is outside its data |
| SVAR4 | Newton iterations in the last increment | a check of how hard the local solve was |

**The flag values.** The flag is a sum of **bits** (1, 2, 4), so every combination gives a different total (3 = 1 + 2, 5 = 1 + 4, 6 = 2 + 4, 7 = all three):

- **1** = plastic strain beyond **0.0999**, the end of our data. Beyond it the flow stress is held constant (perfectly plastic). That is an assumption, not data.
- **2** = temperature below 30 °C or above 300 °C, or the rate, density or G outside the data range: the inputs are outside the planned design box.
- **4** = temperature between **200 and 300 °C**: inside the planned box, but there are no data there (no simulation above 200 °C), so the answer is unvalidated.

So 250 °C alone gives flag **4**, not 2 or 6, because 250 °C is inside 30–300 °C. The flag is **kept for the whole history**: once a point has been outside the data, it stays marked.

**In our project:** on the 5 mm bracket at 2 mm, **102 of 7,304 elements** had flag 1 (648 on the 2.5 mm mesh). The single-element test ended with flag 1 at a plastic strain of 0.1188.

**Why flag rather than block (decision U3).** There were three choices: stop the run, quietly clamp the inputs to the data range, or carry on and mark it. Stopping prevents useful exploration; clamping hides that the model is guessing. Flagging keeps the result **and** makes the extrapolation visible, for example as a contour plot of SVAR3.

## Q7. How do you know the USERMAT works correctly?

**Short answer:** we tested it at two levels. Offline (no ANSYS), the Fortran matched the Python model to 2 × 10⁻¹⁵. Inside ANSYS, a single-element test matched the expected answer to 0.000012 MPa at all 240 steps. This is **verification**, not validation.

**Background: verification and validation.** *Verification* asks "are we solving the equations right?" (does the code do what the model says?). *Validation* asks "are we solving the right equations?" (does the model describe real metal?). Validation needs experiments. We have none, so we can only claim verification.

**Level 1: offline, against Python** (`scripts/verify_umat.py`, gfortran and a small driver, results in `umat/verification.json`). All checks pass:

| Check | Result | What it proves |
|---|---|---|
| Flow stress against the Python model at 2,000 points | max relative difference **2 × 10⁻¹⁵** | the Fortran is the same function as the locked model |
| Slope H against finite differences | 3 × 10⁻⁹ | the chain-rule slope is right |
| Single-element uniaxial stress (4 conditions, 20 or 1,000 increments) | stays on the flow curve to 7 × 10⁻¹⁰; spread 10⁻¹² MPa between increment sizes | the return mapping works and does not depend on the step size |
| Jacobian against finite differences | 10⁻¹⁰ | ANSYS's Newton iterations will converge quickly |
| Range flags | all 5 flag cases correct | extrapolation is reported |
| Plastic strain tensor | matches the uniaxial (p, −p/2, −p/2) to 10⁻¹⁷ | plastic flow keeps the volume constant |

**Level 2: inside ANSYS (MAPDL 2024 R1, 17 Nov).** One cube element (SOLID185) was pulled to **12 % strain** at the study point (100 °C, 10⁻⁴ s⁻¹, ρ 2592, G 24541) in **240 substeps**. A single element under uniform stress has a known exact answer, so this tests the **connection** to ANSYS: argument order, units, state variables and the compiled library. ANSYS's stress matched the expected curve to **1.2 × 10⁻⁵ MPa** at every substep (tolerance 0.1 MPa; the tiny difference is the 8-digit rounding of the output file). Final stress **75.41 MPa**, plastic strain 0.1188, flag 1.

Three set-up problems were found and fixed without touching the Fortran: `OUTRES,SVAR,ALL` was needed to save the state variables, `STORE,MERGE` was needed to export all rows, and the build instructions were corrected for MAPDL 2024 R1.

**Level 3: checks on the bracket.** The USERMAT bracket's stiffness divided by the elastic bracket's is 120.0/140.8 = 0.852, exactly the ratio of the two Young's moduli (65,279/76,600). The highest element stress, 136.0 MPa, equals the model's starting yield stress (136.06 MPa).

**Careful:** never write "validated". Write "verified against the Python model and inside ANSYS; not experimentally validated".

---

# Part 2. Microstructure (porosity) in the FE model: 7 of 10 teams got this

## Q8. How is porosity (the heterogeneous microstructure) included in your FE simulation?

**Short answer:** as an **average (homogenised) property**, not as real holes. Each simulation has **one porosity value** for the whole bracket. Porosity enters through two USERMAT inputs: density, which slightly changes the yield and flow stress, and the shear modulus G, which changes the stiffness and, as a model input, the flow stress.

**Background: two ways to put pores into FE.**

1. **Explicit (micro) modelling:** draw the actual pores in the geometry, usually from a CT scan, and mesh around them. This captures the stress concentration at each pore, but needs a very fine mesh, so it is normally done on a small cube of material (a representative volume element, RVE).
2. **Homogenised (smeared) modelling:** treat the porous metal as a continuous material whose properties depend on the porosity φ. Every element "knows" the porosity only as a number.

Printed AlSi10Mg has two main kinds of pore: small, round **gas pores** and larger, irregular **lack-of-fusion** voids where layers did not fuse properly.

**In our project** (homogenised, uniform):

1. **Density** (USERMAT constant 3) stands for porosity: φ = 1 − ρ/2700 (user-confirmed). It is an input of the JC-PINN, so it slightly changes the **yield and flow stress**.
2. **The shear modulus G** (constant 4) sets the **stiffness** (E = 2G(1 + ν)) and is also a model input, so it changes the flow stress too. In the data, G and density vary independently. In a real part both fall together, so in one study we tied them with G = 25300 × (1 − φ) (decision D5, Q10).

The same φ is given to every element, so the porosity is uniform over the bracket.

**What is not included, and why it matters.**

- the actual pores (size, shape, position), so **no stress concentration** around them;
- pores growing and joining under tension (the mechanism of ductile fracture);
- porosity varying from place to place (for example more pores near surfaces or in thin sections);
- effects of the build direction (anisotropy);
- any effect of porosity on toughness or fatigue.

**The only real "defect" we modelled** is the crack in the critical-flaw-length study (Part 8).

**How it could be improved.**

- Measure the porosity with **CT** and give each element its own φ (a truly heterogeneous field).
- Simulate small **RVEs with real pores** and train the ML model on their averaged response, so pore effects enter the material law.
- Use a **porous-metal plasticity model** such as **Gurson** (Gurson–Tvergaard–Needleman), where the void fraction is a state variable that grows under tension and makes yielding depend on pressure.

**Careful:** the word "heterogeneous" in the question is a trap. Our model is homogeneous. Say so, and then say how it could be made heterogeneous.

## Q9. How does porosity affect the stress in our data?

**Short answer:** only a little. Going from 0 % to 7.85 % porosity lowers the stress by **0.34 %** on average (about 0.3 MPa), but it does so consistently in every comparison.

**Explanation: how we measured it.** To see the effect of one input, change only that input. The data contain **72 pairs** of simulations that are identical in temperature, rate and G and differ **only in density**. Comparing each pair isolates the density effect, like a controlled experiment.

**Results.**

- **Real and consistent:** in **all 72** pairs, lower density gave lower stress. An effect that has the same sign 72 times out of 72 is not noise, even though it is small.
- **Small:** −0.34 % on average over 0 → 7.85 % porosity.
- **Grows with temperature:** −0.25 % at 30 °C, −0.30 % at 100 °C, −0.53 % at 200 °C.
- **Compared with the other inputs:** changing G over its range changes the stress by 5.45 %, about **16 times more**. In the exploratory analysis one density step moved a curve by about 0.2 MPa, against about 3 MPa for one G step, 17 MPa for one rate step and 22 MPa for one temperature step.

**What the models did with it.**

- **Equation 1 missed it:** the data imply a porosity exponent r ≈ 0.041, but the fit put r at its lower bound of 0. An effect of 0.3 MPa is buried under Equation 1's misfit of about 10 MPa, so least squares cannot "see" it.
- **The JC-PINN caught it** through its correction network, which has density as an input: it predicts **−0.31 %** (data −0.34 %), with the same sign in all 72 pairs, a pair-by-pair correlation of 0.97 over the 24 full-range pairs, and the same growth with temperature (0.18 / 0.26 / 0.60 %).

**Careful:** r ≈ 0 does **not** mean real pores are harmless. It means that *in these simulations* density alone changes the stress very little (see Q12).

## Q10. Why did we assume G = 25300 (1 − φ)? Why is the result called a "lower estimate"?

**Short answer:** we needed a rule for how stiffness falls with porosity, and the data did not give one. This linear rule fits the data's three G values exactly, but it is the **gentlest possible fall** (an upper limit on stiffness), so the real porosity effect is probably bigger.

**Background: why pores reduce stiffness.** Pores carry no load. The solid around them has to carry the force through a smaller, more winding path, so the porous material is less stiff. Common relations (G₀ = the shear modulus of dense metal):

| Relation | Formula | Comment |
|---|---|---|
| **Linear (Voigt) rule** | G = G₀(1 − φ) | assumes every part strains equally (springs in parallel); the **upper bound** for any pore shape |
| Dewey–Mackenzie (dilute round pores) | G = G₀(1 − 1.88 φ) at ν₀ = 0.33 | valid for small φ |
| Hashin–Shtrikman upper bound | G = G₀(1 − φ)/(1 + βφ) | tighter bound for randomly placed round voids |
| Spriggs (exponential) | G = G₀ e^(−bφ)^ | b must be fitted to measurements |

Real lack-of-fusion pores are irregular and sharp, and lower the stiffness faster than formulas for round pores.

**Why we chose the linear rule (decision D5, by the user, 17 Nov).**

1. **It fits the data's G levels exactly:** 25300 × 0.97 = 24541 and 25300 × 0.9215 = 23313.95, the G values at φ = 3 % and 7.85 %. This suggests the data's generator used the same rule.
2. **It keeps every input inside the data's G range**, so the model does not extrapolate in G (no flag 2). The Mackenzie slope would give G = 21,569 MPa at 7.85 %, below the data's lowest G.

At 4 % it gives G = 24288 MPa (E = 64,606 MPa). Do not mix this up with the original study point, which uses the data's middle level G = 24541 MPa.

**Why "lower estimate".** The linear rule is the **upper limit** of stiffness: no real pore shape gives a stiffer material, and real pores reduce G **faster**. So the porosity effect we calculate with it (−3.38 % in peak force, Q11) is probably **on the small side**.

**Careful:** the Voigt rule is a rigorous bound on the *elastic stiffness*, not a proven bound on the nonlinear *peak force*. So say "a lower estimate under D5", not "a minimum". There is no measured G(φ) for our material (open question Q4).

## Q11. What did porosity do to the bracket?

**Short answer:** with density alone, almost nothing (−0.17 % in peak force). With the stiffness also falling, a small but clear drop: stiffness −7.85 %, peak force **−3.38 %**, force at 2 mm −5.12 %.

**Explanation: two bracket studies** (USERMAT, 100 °C, 10⁻⁴ s⁻¹, 5 mm mesh).

**Study 1: density only (G fixed at 24541 MPa).**

| φ | ρ (kg/m³) | Peak (kN) | Force at 2 mm (kN) |
|---:|---:|---:|---:|
| 0 % | 2700 | 100.6 | 86.4 |
| 4 % | 2592 | 100.5 | 86.3 |
| 7.85 % | 2488.05 | 100.4 (**−0.17 %**) | 86.2 (−0.27 %) |

The bracket simply inherits the material's tiny density effect: a single element at the same conditions changes by −0.15 % near first yield. By contrast, the data's range of G at φ = 4 % moves the peak by −1.97 % and +1.29 %. **Per percent change of the input, G acts about 19 times more strongly than density** on the bracket peak.

**Study 2: density and G together (G = 25300(1 − φ), decision D5).**

| φ | G (MPa) | Stiffness (kN/mm) | Peak (kN) | Force at 2 mm (kN) |
|---:|---:|---:|---:|---:|
| 0 % | 25300 | 123.7 | 101.9 | 88.1 |
| 4 % | 24288 | 118.7 | 100.1 | 85.7 |
| 7.85 % | 23313.95 | 114.0 (**−7.85 %**) | 98.4 (**−3.38 %**) | 83.6 (**−5.12 %**) |

**How to read it.**

- **Stiffness falls by exactly 7.85 %**, the same as G. In an elastic structure (with ν fixed) the stiffness is proportional to E, and E is proportional to G.
- **The peak falls less (−3.38 %).** The peak is controlled mainly by the flow stress, which falls by about 2.3 % near yield in this coupled case, plus part of the elastic loss.
- **The force at 2 mm falls more (−5.12 %),** because further along the curve the material's porosity effect grows (−6.77 % at the end of the data).

**Conclusion:** porosity acts on the bracket **mainly through the stiffness (G)**, not through density. Because D5 is the stiffest possible rule, −3.38 % is a lower estimate (Q10). The peak and the force at 2 mm are after-yield values, so like all post-yield forces they depend on the mesh (Q14, Q15).

## Q12. The literature says porosity is very harmful. Why is our effect so small?

**Short answer:** our model captures only part of what pores do, and we calculated the quantity that pores affect least: the peak force under one steady pull. There is no contradiction.

**Explanation: five reasons.**

1. **Our data changed density alone,** and density alone changes the simulated stress very little (−0.34 %, Q9).
2. **Stiffness:** once G also falls with porosity, the effect on the bracket is 20 times bigger (−3.38 %). Even that is a lower estimate, because we assumed the stiffest possible G(φ) (Q10).
3. **No real pores, so no stress concentration.** *Background:* a hole concentrates stress. A round pore under tension roughly doubles the local stress next to it, and a sharp, irregular lack-of-fusion void does more. Cracks start at these hot spots. A homogenised model (Q8) averages them away. It also has no pore growth and joining, which is how porous metals actually tear apart.
4. **What the literature measures.** Pores mostly reduce **ductility** (how far the metal stretches before breaking) and **fatigue life** (how many load cycles it survives). Both are controlled by the *worst single pore*, where a crack starts. We calculated a **peak force under one steady pull**, which depends on the *average* strength over a large region. That is the quantity least sensitive to pores.
5. **Fracture:** no published relation between fracture toughness and porosity was found for printed AlSi10Mg, so porosity entered our crack check only through the stiffness and the collapse load (limit load −2.3 %, residual strength of a 30 mm crack −2.0 %).

**How to say it in the exam:** "Our result is a lower estimate of one effect (average stiffness and strength under monotonic load). The large effects in the literature are on ductility, fatigue and fracture, which our homogenised model does not include."

---

# Part 3. Mesh: 6 of 10 teams got this (often as the 9-point question)

## Q13. Which mesh and element type did you use, and why?

**Short answer:** about **7,300 quadratic brick elements (SOLID186)** of about 5 mm, swept in 8 layers through the 40 mm thickness: 7,304 elements (7,240 bricks and 64 wedges) with 34,763 nodes. The 2D crack model used quadratic PLANE183 elements with quarter-point elements at the crack tip.

**Background: what the element names mean.**

- **SOLID186** is a 20-node brick: 8 corner nodes plus 12 mid-side nodes. Because of the mid-side nodes its shape functions are **quadratic**: along an edge the displacement can vary as a parabola, so the strain can vary linearly inside the element and **the edges can curve** to follow a round surface. It also has degenerate forms (a wedge, or prism, and a tetrahedron) for places a brick does not fit.
- **SOLID185** is the 8-node **linear** brick: straight edges, displacement varying linearly.
- **PLANE183** is the 8-node quadratic element for 2D models (we used it in plane strain).

**Why quadratic?**

- **Bending.** The bracket arm bends under the pin load. Linear elements represent bending poorly: unless specially enhanced, they "lock" (they are too stiff in bending), so you need many layers of them. Quadratic elements capture bending well with few layers.
- **Curved geometry.** The R10 fillet and the Ø10 bore are curved; curved element edges follow them closely, and these are exactly where the stresses are highest.

**Why bricks rather than tetrahedra?** The bracket is a straight 40 mm **extrusion** of a 2D profile, so it can be meshed by **sweeping**: mesh the profile once, then copy it through the thickness in 8 neat layers of 5 mm. Bricks give more accuracy for the same number of nodes and well-shaped, regular elements. **Linear** tetrahedra are too stiff, especially in plasticity: plastic flow keeps the volume constant, and linear tetrahedra cannot deform that way without locking. The 64 wedges are where the swept profile needed triangles.

**The crack model** (Part 8) used 2D **PLANE183** elements, about 2 mm, with special **quarter-point elements** at the crack tip. *Background:* at a crack tip the stresses rise as 1/√r (r = distance from the tip). Moving the mid-side nodes of the elements around the tip to the quarter points makes the element's strain vary exactly as 1/√r, so the singular field is captured without an extremely fine mesh (ANSYS command `KSCON`).

**Other meshes:** the single-element USERMAT test used one SOLID185 cube. The model re-made in Workbench 2024 R1 used its own swept 5 mm mesh of 6,696 SOLID186 elements (Q15).

## Q14. What happened when you made the mesh finer? Why?

**Short answer:** the **stiffness did not change** (−0.11 %), but the **peak force dropped by 9.8 %** (100.5 → 90.6 kN) and the forces after the peak by up to 19 %. The plastic strain kept rising (0.12 → 0.32). This happens because our material **softens**: the deformation concentrates into a band one element wide, so a finer mesh gives a thinner, weaker band.

**The study.** Every element was split 2 × 2 × 2 using its own shape functions, giving **58,432 elements of about 2.5 mm** (255,111 nodes), with the same geometry, supports and load. This is a uniform refinement of the same mesh, not a new mesh.

| 5 mm → 2.5 mm | Our model (softening) | Hardening material (EP card) |
|---|---|---|
| Stiffness | −0.11 % (no real change) | −0.11 % |
| Peak force | **−9.8 %** (100.5 → 90.6 kN), peak moves from 1.150 to 0.845 mm | −0.69 % |
| Later forces | −14.3 % at 1 mm, −19.2 % at 1.150 mm, −10.3 % at 2 mm | < 1 % |
| Largest plastic strain | 0.12 → 0.32 (×2.66, still rising) | ×1.51 |
| Elements beyond the data (flag 1) | 102 → 648 | – |
| Run time | 46 s → 3,635 s | – |

**How to read it.**

- **Stiffness unchanged:** the elastic part is converged, which also proves that the supports and load were carried over to the fine mesh correctly.
- **After yield, not converged:** the forces change by 10–20 % and the plastic strain is still growing.
- **The hardening comparison is the key:** with the hardening EP card, the same refinement changes the force by at most 0.7 %. So **93–98 % of our model's change comes from the softening**, not from the mesh being poor.

**Why softening makes the result depend on the mesh (localisation), step by step.**

1. Once the metal yields, some element always strains a little more than its neighbours. (In our bracket yield starts at the R10 fillet; after the peak the strain concentrates at the loaded half of the bore.)
2. In a **softening** material, an element that yields becomes **weaker** as it stretches.
3. Being weaker, it stretches even more easily, while its neighbours unload and stay elastic.
4. So all the further stretching crowds into that one zone: the deformation **localises** into a band.
5. In an ordinary (local) material model nothing sets how wide the band should be, so it becomes as thin as the smallest thing available: **one element**.
6. A finer mesh gives a thinner band, so less material yields, less energy is needed, and the force is lower. Refining again lowers it again: the answer **never settles**.

A **hardening** material does the opposite: an element that yields becomes *stronger*, so the neighbours take over the load and the plastic zone spreads out. The force then barely notices the mesh.

*Background:* mathematically, when H < 0 the equations of the boundary-value problem lose a property called ellipticity; the problem becomes "ill-posed" and has no unique, mesh-independent answer.

**Meaning:** forces **after yielding, including the peak**, are not a reliable strength. They belong to this particular mesh. The stiffness and everything before first yield are reliable. (Even for the hardening EP card, the *local* peak plastic strain at the fillet grew ×1.51, so peak strains at stress concentrations need a finer study too.)

## Q15. How does mesh size affect the sensitivity to porosity and strain rate?

**Short answer:** the **stiffness part** of the porosity effect is safe from the mesh, but the **after-yield part** may change with the mesh; we did not test it. The strain rate is a fixed input of our USERMAT, so the mesh cannot change it in our runs.

**Porosity.** All porosity runs were done on the 5 mm mesh only.

- **The stiffness drop (−7.85 %) is reliable.** It is an elastic result, and the elastic stiffness changed by only 0.11 % when the mesh was refined.
- **The peak and after-peak changes (−3.38 %, −5.12 %) are differences between runs on the same mesh.** Part of the mesh error is common to both runs and cancels in the difference, like weighing two objects on the same badly calibrated scale: the *difference* is more reliable than either weight. But the error does not cancel completely: the finer mesh peaks earlier (0.845 mm instead of 1.150 mm), at a different state of the softening, so the size of the porosity change could also be different. **Not tested;** it is a limitation. The test would be to rerun φ = 0 and 7.85 % on the 2.5 mm mesh.

**Strain rate.**

- In the bracket runs the strain rate is a **fixed number** (USERMAT constant 2 = 10⁻⁴ s⁻¹), not the actual rate at which each element is deforming. So the mesh cannot change it, and we have no study of rate on the bracket.
- *Background:* in a truly rate-dependent model, the rate would be computed in each element. Inside a localisation band the strain rate is higher; with C > 0 that raises the stress there and resists the localisation. This builds in a length scale linked to the loading rate, so rate dependence partly **reduces** the mesh problem (a form of regularisation, Q16). Our USERMAT cannot do this.

**Mesh type.** A different mesh of the same size (the one Workbench made, 6,696 elements) gave the same stiffness (120.0 kN/mm) but a peak 2.3 % higher (102.9 kN at 1.22 mm) and 7.8 % more force at 2 mm (93.0 against 86.3 kN). So after yield even the *arrangement* of the elements matters, not just their size.

## Q16. What are "localisation" and "regularisation"?

**Short answer:** *localisation* is all the deformation crowding into a thin band. *Regularisation* is giving the model a built-in **length** (or energy), so the band has a real width and the answer stops depending on the mesh.

**Localisation.** In real metals, localisation is physical: a tensile bar necks, and shear bands form. But in a real material the band has a definite width set by the microstructure (grains, pores and so on). A classic **local** material model relates stress to strain at a single point; it contains no length, so it cannot say how wide a band should be. In FE the band therefore becomes **one element wide**.

**Why that is a problem: an energy argument.** The energy used up in a band, per unit area of band, is roughly

$$
\text{energy per area}\approx h\int\sigma\,d\varepsilon_p ,
$$

where h is the band width. If h = the element size, the energy goes to zero as the mesh is refined: the model predicts that failure costs **no energy** in the limit, which is not physical. The forces after the peak keep dropping with every refinement and never converge.

**Regularisation: ways to give the model a length.**

- **Crack-band method:** scale the softening slope with the element size so that the energy per unit area of band (the fracture energy) stays constant whatever the mesh. Needs the fracture energy.
- **Nonlocal models:** the yield stress at a point depends on the average plastic strain over a small region of radius ℓ around it.
- **Gradient models:** add a term with ℓ² × (the second derivative of plastic strain) to the yield condition, so sharp jumps in strain are penalised.
- **Phase-field or cohesive-zone models:** represent the fracture itself, with a fracture energy.
- **Rate (viscous) regularisation:** a little rate dependence slows localisation down; it must then be calibrated.

Each method needs an **extra material parameter** (a length or an energy). Our data are single-point material curves with no spatial information, so they cannot provide one.

**In our project:** the model has **no regularisation**. It is listed as future work. That is why we say the bracket's post-yield forces, including the peak, are mesh specific.

---

# Part 4. The material equation: 5 of 10 teams got this

## Q17. Write and explain the Johnson–Cook model.

**Short answer:** the Johnson–Cook (JC) model gives the yield (flow) stress as **three factors multiplied together**: one for strain hardening, one for strain rate and one for temperature.

$$
\sigma_y=\underbrace{\left(A+B\,\varepsilon_p^{\,n}\right)}_{\text{strain hardening}}\;
\underbrace{\left(1+C\ln\dot\varepsilon^{*}\right)}_{\text{strain rate}}\;
\underbrace{\left(1-T^{*m}\right)}_{\text{temperature}},
\qquad
\dot\varepsilon^{*}=\frac{\dot\varepsilon}{\dot\varepsilon_0},\quad
T^{*}=\frac{T-T_r}{T_m-T_r}
$$

**Explanation of each factor.**

- **A + Bε~p~^n^ (strain hardening).** A is the yield stress at the reference rate and temperature. As a metal is deformed plastically, dislocations multiply and tangle, so it gets harder to deform further. B (MPa) says how much, and n how quickly the hardening slows down. ε~p~ is the equivalent plastic strain.
- **1 + C ln ε̇\* (rate).** Metals are a little stronger when loaded faster. The effect is roughly proportional to the *logarithm* of the rate, so making the test 10 times faster always adds about the same amount (C × 2.303). At the reference rate ε̇₀ the factor is exactly 1.
- **1 − T\*ᵐ (temperature).** Heat helps dislocations move, so the metal gets weaker. T\* is the **homologous temperature**: 0 at the reference (room) temperature and 1 at the melting point, where the factor reaches 0 (no strength). m sets the shape of the fall.

**Why it is popular:** it is simple, it has only five constants (A, B, n, C, m) plus reference values, each can be found from standard tests (tension at room temperature for A, B and n; tests at different rates for C; hot tests for m), and it is built into ANSYS, LS-DYNA and Abaqus.

**Its main weakness:** because it is a product of separate factors, temperature and rate can only scale the curve **up or down**; they cannot change its **shape**. It also has no softening in its classic form. Both matter for us (Q18 and Q19).

## Q18. How is your Equation 1 different?

**Short answer:** we changed one sign (plus to minus, because every curve softens) and added two factors, one for the shear modulus and one for porosity.

$$
\sigma_{JC}=\left[A-B\,\varepsilon^{\,n}\right]\,\left[1+C\ln\dot\varepsilon^{*}\right]\,\left[1-T^{*m}\right]\,\left[\frac{G}{G_0}\right]^{q}\,\left[1-\phi\right]^{r}
$$

**The three changes.**

1. **Minus instead of plus:** in all 73 of our curves the stress *falls* as strain grows. With a minus sign the strain factor falls too: its slope is −nBεⁿ⁻¹ < 0.
2. **[G/G₀]^q^, the shear modulus effect:** with q ≥ 0, a lower G gives a lower stress.
3. **[1 − φ]^r^, the porosity effect:** with r ≥ 0, more porosity gives a lower stress.

**Fixed values (chosen, not fitted).**

| Quantity | Value | Why |
|---|---|---|
| Reference rate ε̇₀ | 10⁻⁵ s⁻¹ | the slowest rate in the data, so ln ε̇\* = 0, 2.303 and 4.605 for our three rates |
| T\* | (T − 30)/(600 − 30) | 30 °C (the lowest data temperature) as reference, 600 °C as melting; T\* = 0, 0.1228, 0.2982 for 30, 100, 200 °C |
| G₀ | 25300 MPa | the data's highest G |
| φ | 1 − ρ/2700 | density stands for porosity |
| ε | total axial strain E11 | the data have no elastic part to subtract (decision M4) |

**Fitted values** (bounded least squares on the 36 training cases, from 8 starting points): **A 148.77 MPa, B 526.23 MPa, n 0.828, C 0.0292, m 1.113, q 0.717, r = 0.**

**Safety limits on the constants.**

- **B is written as B = Aβ/0.1ⁿ with β ≤ 0.99.** Then A − Bεⁿ ≥ 0.01A > 0 for every strain up to 0.1, so the strain factor can never become zero or negative inside the data.
- **C, q and r cannot be negative,** so no trend can have the wrong direction. Without this limit the fit gave r = −0.027, which would mean porosity *raises* the stress.

**Worked example** (Equation 1 alone at the study point: 100 °C, 10⁻⁴ s⁻¹, φ = 4 %, G = 24541 MPa, ε = 0.05):

| Factor | Calculation | Value |
|---|---|---:|
| strain | 148.769 − 526.229 × 0.05^0.82756^ | 104.66 MPa |
| rate | 1 + 0.029247 × ln 10 | 1.0673 |
| temperature | 1 − (70/570)^1.11323^ | 0.9032 |
| modulus | 0.97^0.71732^ | 0.9784 |
| porosity | 0.96⁰ | 1 |
| **σ~JC~** | 104.66 × 1.0673 × 0.9032 × 0.9784 × 1 | **98.71 MPa** |

The locked JC-PINN gives 99.39 MPa at the same point.

## Q19. Why is Equation 1 alone not good enough?

**Short answer:** it gives **every condition the same curve shape**, but in our data the shape changes strongly with temperature and rate. Temperature, rate, G and porosity only multiply the curve; they cannot bend it differently.

**The proof in one line.** Divide the stress at one strain by the stress at another, at the same condition:

$$
\frac{\sigma_{JC}(\varepsilon_2)}{\sigma_{JC}(\varepsilon_1)}=\frac{A-B\varepsilon_2^{\,n}}{A-B\varepsilon_1^{\,n}} .
$$

The rate, temperature, modulus and porosity factors appear in both and **cancel**. So the fraction of stress kept between two strains is the same at every condition. *Picture:* Equation 1 has one rubber stamp of the curve shape and can only print it larger or smaller.

**With our constants:** the stress at 10 % strain is always **0.476** of the stress at the start. In the data this fraction is:

| Condition | End / start stress |
|---|---:|
| 30 °C, 10⁻⁵ s⁻¹ (cold, slow) | **0.71** |
| 30 °C, 10⁻³ s⁻¹ | 0.49 |
| 200 °C, 10⁻⁴ s⁻¹ | 0.20 |
| 200 °C, 10⁻⁵ s⁻¹ (case 60, hot, slow) | **0.06** |

So Equation 1 is too steep for cold, slow curves and far too flat for hot ones.

**Consequences:** Equation 1 alone has an error of **7.37 MPa** on the test set (about 7 % of the stress; worst curve 13.47 MPa), 10.24 MPa in case cross-validation and 13.95 MPa on hidden temperature/rate groups.

**It is the form, not a bad fit.** Even fitting A − Bεⁿ separately to each training curve (three constants per curve) leaves a mean error of 0.84 MPa, while a cubic polynomial per curve reaches 0.30 MPa. The power-law shape itself is a limit. So a correction that can **change the shape with the condition** is needed: that is the network in the JC-PINN (Q20).

## Q20. What is the JC-PINN (σ = σ~JC~ × exp(δ))?

**Short answer:** Equation 1 multiplied by a **correction factor** exp(δ) from a small neural network. The network starts at zero, so before training the model *is* Equation 1; training adds only what the equation misses, mainly the change of curve shape with condition.

$$
\hat\sigma(\mathbf x)=\sigma_{JC}(\mathbf x;\theta)\cdot\exp\left(\delta(\mathbf z)\right),\qquad
\mathbf x=(T,\ \log_{10}\dot\varepsilon,\ \rho,\ G,\ E_{11})
$$

**Explanation of each part.**

- **σ~JC~ (the physics part):** Equation 1 (Q18). It gives the trends the right direction, and seven constants with physical names.
- **δ (the network):** a small neural network with 5 inputs → 16 → 16 → 1 output and tanh activations. The inputs are standardised (z = (x − mean)/standard deviation, using training statistics), so inputs of very different size (density ≈ 2600, strain ≈ 0.05) count equally. It has **385 numbers**: 16 × 5 + 16 (first layer) + 16 × 16 + 16 (second) + 16 + 1 (output).
- **exp(δ) (the correction factor):** exp(δ) = 0.9 means "10 % below Equation 1", exp(δ) = 1.1 means 10 % above. Because exp is always positive, the stress can never become negative. In logarithms the model is a simple sum, ln σ̂ = ln σ~JC~ + δ, so the network adds a correction to the log of the stress.
- **Zero start:** the output layer's weights start at zero, so δ = 0 and exp(δ) = 1. Before training the model is exactly Equation 1; training moves it only as far as the data require.
- **tanh:** smooth and bounded, so the model and its slopes are smooth. That matters for the exact slope H in the USERMAT (Q3).
- **Joint training:** Equation 1's constants are trained together with the network (this beat keeping them frozen in the selection).
- **Five copies** (seeds 0–4) were trained and averaged (Q47).

**Training in one paragraph.** All 4,320 training points (36 curves × 120 points) are used at every step. The loss is the squared error (scaled by 27.376 MPa, the spread of the training stresses) plus a strong weight penalty (α = 1) that keeps the network smooth. Adam runs for 1,500 steps (learning rate 0.005), then L-BFGS for up to 2,500 iterations to polish the result. Each copy takes 12–17 s.

**How much the network does.** On the test set the average size of δ is 0.47 (largest 0.92), so the correction is large: the network really reshapes Equation 1's curves.

**Why "PINN"?** A physics-informed neural network puts physics into a network. Ours does it through its **structure** (Equation 1 is built in, and the model starts as Equation 1). The physics penalty in the loss was tested but switched off (λ = 0, Q48). The most precise name is an *equation-backbone (grey-box) hybrid*, kept under the project name JC-PINN.

## Q21. Why use a Johnson–Cook-type equation for the ML model, and not a simple polynomial?

**Short answer:** Johnson–Cook has **meaning**; a polynomial is just curve fitting. Every JC constant is a named physical effect with a sign we can control, while polynomial coefficients mean nothing and behave badly outside the data.

**Johnson–Cook (our Equation 1).**

- Every constant means something: A strength, B and n the strain shape, C the rate effect, m the heat effect, q the stiffness effect, r the porosity effect.
- We can force each trend to go in the right direction (C, q, r ≥ 0; the strain factor stays positive).
- It needs only **7 constants** for 5 inputs.
- It gives the network a sensible starting point (the zero start, Q20).

**A polynomial.**

- The coefficients have no physical meaning, so nothing can be checked against physics.
- A full polynomial in 5 inputs grows quickly: up to cubic terms it already has 56 coefficients.
- Inputs of very different size (rate 0.00001–0.001, density ≈ 2700) make the fitting equations badly conditioned, giving huge, unstable coefficients.
- Outside the data, polynomial terms like x³ shoot off without limit, and can even give **negative stress**.

**Honest note:** Equation 1 alone was too rigid (Q19), so we added a network. A network *without* Equation 1 (the "control", Q23) was slightly more accurate. So Johnson–Cook gave us **understanding** (named constants, correct trends, a stated starting law), **not extra accuracy**.

## Q22. Why a PINN-style model and not another ML model?

**Short answer:** we wanted a model with **real physics inside** that also behaves well at **conditions it has not seen**. Pure physics was too rigid, a pure network was precise but poor at new conditions, and the hybrid sat between them.

**Three kinds of model compared on the same data.**

| Model | Test set (random split) | Unseen temperature/rate groups |
|---|---:|---:|
| Equation 1 alone (pure physics) | 7.37 MPa (too rigid) | 13.95 MPa |
| Plain neural network (MLP of 2 Nov, pure data) | **0.143 MPa** | 11.90 MPa |
| **JC-PINN (hybrid)** | 0.439 MPa | **6.23 MPa** |

**Explanation.**

- **Interpolation and extrapolation are different skills.** The random test set mostly asks the model to fill in between similar training curves (interpolation), which a flexible network does very well. Hiding a whole temperature/rate group asks it to predict a condition it has never seen (extrapolation), which is closer to real use. The JC-PINN has about **half the MLP's error** there.
- **The physics backbone helps away from the data:** the trends go the right way, the stress stays positive, and the constants can be read.
- **The physics penalty did not help.** A classic PINN adds a "physics penalty" (weight λ) that pulls the model towards the equation at extra points. We tested 14 settings; **λ = 0 (no penalty) scored best** (Q48), because Equation 1 is about 10 % off and pulling towards it made things worse. So physics enters our model through its *structure*, not through the penalty.

**Careful:** the unseen-group scores were part of how the JC-PINN was chosen, so they are not a fully independent comparison. And the control (Q23) shows that the gain over the MLP comes mainly from the training recipe (strong weight penalty, log-space output), not from Equation 1.

## Q23. What is the "control" model, and what did it show?

**Short answer:** the control is the same network trained the same way **but without Equation 1**. It was slightly more accurate, which shows that Equation 1 adds understanding, not accuracy.

**Background: what a control is.** To find out what one ingredient does, keep everything else identical and remove only that ingredient. Any difference is then caused by that ingredient.

**How it was built.** Exactly like the JC-PINN (same network, recipe, data splits and seeds), except that Equation 1 was replaced by a constant (every Equation 1 factor equal to 1). It was built **after the lock** and not used to choose anything (decision A1).

| | Case CV | Unseen groups | Score | Test |
|---|---:|---:|---:|---:|
| JC-PINN (with Equation 1) | 2.098 | 6.235 | 4.166 | 0.439 |
| **Control (no Equation 1)** | **1.315** | **5.629** | **3.472** | **0.338** |

(MPa.) The control is better on every measure.

**Why.** Equation 1 forces one curve shape (Q19), and the network spends effort undoing it. Also, with joint training, the split of the stress between Equation 1 and the correction is not unique: a change in a constant can be offset by a change in δ.

**What we conclude.**

- On these data, Equation 1's separable form **does not improve accuracy**.
- The JC-PINN's advantage over the old MLP at unseen conditions comes from the **training recipe** (strong weight penalty α = 1 and the log-space output), not from Equation 1.
- Equation 1 provides **interpretability**: named constants with the right signs, a model that starts from a stated law, and a 17-fold improvement over the law alone.

**Why we still kept the JC-PINN.** The project's question was whether Equation 1 can govern the model, and the JC-PINN answers it. More importantly, **swapping models after seeing test results would be cheating the test**: the test then becomes part of the model choice and its score is no longer honest. So we report the control openly rather than switch to it. Finding that the equation is too rigid is a result, not a failure.

---

# Part 5. Ranking the inputs: 4 of 10 teams got this

## Q24. Rank strain, temperature, strain rate, shear modulus and porosity by their effect on plastic deformation.

**Short answer: strain ≈ temperature > strain rate > shear modulus > porosity.**

**How the ranking was made.** Change one input over its range while keeping the others fixed, and measure the percentage change in the flow stress (the resistance to plastic deformation). Because some effects grow along the curve, the start and the end of the curve are reported separately. The temperature and rate figures are from our model at the study point (φ = 4 %, G = 24541 MPa); the data give the same picture.

| Input | How much it changes the stress | Rank |
|---|---|---|
| **Strain** | Stress falls about **50 %** from 0 to 10 % strain on average over the data (138 → 68 MPa); at the study point 136 → 75 MPa (−45 %) | 1 |
| **Temperature** | 30 → 200 °C (at 10⁻⁴ s⁻¹): **−14 %** at the start of the curve but **−73 %** at 10 % strain | 1–2 |
| **Strain rate** | 100× faster (at 100 °C): **+25 %** at the start but **−16 %** at the end (the curves cross; the data show −18 to −21 % at the end) | 3 |
| **Shear modulus G** | 25300 → 23314 MPa (its full range): **−5.45 %** | 4 |
| **Porosity (density)** | 0 → 7.85 %: **−0.34 %** | 5 |

**Explanation of each.**

- **Strain:** every curve softens, so strain itself causes the largest change.
- **Temperature:** heat weakens the metal, and the effect **grows** along the curve: hot curves soften much faster (Q19). Temperature controls *how fast* the curve falls, so it ties with strain.
- **Strain rate:** faster loading starts higher but softens faster, so the curves cross; the effect is moderate because all our rates are slow (10⁻⁵ to 10⁻³ s⁻¹).
- **G:** sets the general stress level; a moderate, steady effect.
- **Porosity (density alone):** tiny in these simulations (Q9).

**Careful:** this ranks the inputs *in these simulations*. In a **real** part, porosity also lowers G and creates cracks, so it matters more than rank 5 suggests (Q12).

---

# Part 6. Explaining our results: the usual 9-point questions

## Q25. Explain the bracket's force–displacement curve.

**Short answer:** we pushed the bore up by 2 mm and recorded the reaction force. The force rose linearly, bent over as the metal yielded, reached a **peak of 100.5 kN at 1.15 mm**, and then **fell to 86.3 kN at 2 mm**, because our material softens.

**The set-up.** Both mounting faces (at x = 210 mm) are fixed. A displacement UY = +2 mm is imposed on the upper half of the Ø10 mm bore (Q35). The **x-axis** is how far the bore was pushed (0 to 2 mm); the **y-axis** is the reaction force at the mounting (kN).

**The JC-PINN curve, phase by phase.**

1. **Elastic (straight line).** Slope = stiffness = **120.0 kN/mm**. It is lower than the elastic card's 140.8 kN/mm only because our Young's modulus is lower (65,279 against 76,600 MPa).
2. **First yield.** The highest elastic stress is at the R10 fillet: 3.788 MPa per kN of load (the elastic run's peak nodal von Mises stress there). By that estimate the fillet reaches our yield stress of 136.06 MPa at 136.06/3.788 ≈ **35.9 kN**, the limit load of Q38. In the USERMAT run itself the first plastic strain appears at the fillet a little later, at **UY = 0.55 mm** (on this mesh there is still no plastic strain at 42.0 kN); the 35.9 kN estimate is not mesh converged (Q38). From first yield the curve starts to bend.
3. **Spreading plasticity.** More regions yield (the fillet, then the loaded half of the bore). Because yielded regions soften, the force rises more and more slowly.
4. **Peak (100.5 kN at 1.15 mm).** The point where the weakening of the yielded regions outweighs the extra stiffness of the parts still elastic.
5. **Falling branch (86.3 kN at 2 mm).** The plastic strain **localises** at the loaded half of the bore (Q14); 102 elements are beyond the data's strain range (flag 1).

**The other two curves on the same plot.**

- **Elastic card:** a straight line to 281.5 kN at 2 mm, because it never yields (Q32).
- **Elastic–plastic (EP) card:** yields, then keeps getting stronger (hardening): 220.5 kN at 2 mm and still rising. It is a different material (Q31).

**Two checks that the curve is right.** The stiffness ratio 120.0/140.8 = **0.852** equals the ratio of the two Young's moduli (65,279/76,600); and the highest element stress in the bracket, **136.0 MPa**, equals our model's starting yield stress.

**Why a pushed displacement, not a force:** so that ANSYS could follow the force *down* after the peak (Q35).

**Careful:** the 100.5 kN peak is a numerical peak under displacement control and depends on the mesh (−9.8 % on the finer mesh). It is **not** a failure load, an ultimate load or a design value.

## Q26. Is the falling force (softening) reasonable?

**Short answer:** numerically yes: the bracket softens because every material curve softens, and the USERMAT reproduces the material exactly. Physically we can only say it is as reasonable as the data. The **peak is not a real strength**, because it depends on the mesh.

**Consistent with the material.** All 73 input curves soften, so the bracket must soften too. The single-element test showed the USERMAT reproduces the model's curve exactly (Q7), so the falling force is an honest consequence of the data, not a numerical error.

**Why do the data soften? Unknown.** The simulation generator was not documented (open question Q2). *Background:* metals can show falling stress for several reasons:

- **heating** during fast deformation (less likely at slow rates like ours, where the test stays close to constant temperature);
- **damage:** pores growing and joining, which would fit a porous printed alloy;
- **necking** of a test bar: a change of shape, not of the material; if the curves were recorded as average stress on the original area, necking would look like softening;
- **recovery** at high temperature.

We cannot tell which one the generator used, so all of these are guesses. Note also that the data have **no elastic segment**: they start yielding at the first point, which is unusual for a measured metal curve.

**The consequence:** in a softening material the peak and the fall depend on the mesh (−9.8 % with smaller elements, Q14). So 100.5 kN is **not** a breaking load or a design value.

**How to say it in the exam:** "Numerically consistent with the data; physically unconfirmed because the data generator is undocumented; mesh dependent, so the peak is not a strength."

## Q27. Explain the test results.

**Short answer:** on 37 unseen simulations the model's typical error was **0.439 MPa**, about **0.4 % of the stress**. It explains 99.95 % of the variation (R² = 0.99952) and is 17 times better than Equation 1 alone.

**The protocol.** The model was chosen on training data only, **locked** (fingerprinted, Q46) before the test files were opened, and then scored **once**. Nothing was changed after scoring.

**The numbers, explained.**

| Measure | Value | What it means |
|---|---:|---|
| Mean curve RMSE | **0.439 MPa** | the typical error of a curve (Q28); relative to each curve's stress, about 0.4 % (mean normalised RMSE 0.42 %) |
| Median / worst / best curve | 0.395 / 0.841 (case 10) / 0.093 MPa | even the worst curve is below 1 MPa |
| R² | **0.99952** | the predictions explain 99.95 % of the variation in the test stresses |
| Points within ±1 MPa | **94.9 %** (80.2 % within ±0.5; 98.8 % within ±2) | almost every single point is close |
| Mean absolute error | 0.327 MPa (0.38 % of the stress) | the average size of a point error |
| Bias (mean signed error) | +0.009 MPa; 17 curves slightly high, 20 slightly low | no tendency to over- or under-predict |
| Training error | 0.356 MPa | close to the test error, so the model **did not over-fit** |
| Equation 1 alone | 7.37 MPa | the JC-PINN is **17 times better**, and better on all 37 curves |

**Where the error sits.** The error grows only near the end of the curves, where the softening is steepest (mean absolute error 0.25, 0.23 and 0.51 MPa in the first, middle and last third of the strain range).

**Careful:** this test is not fully blind (Q46), and a random split mostly tests interpolation. At unseen temperature/rate conditions the error is larger (6.23 MPa, Q30).

## Q28. What is RMSE?

**Short answer:** RMSE (root-mean-square error) is the **typical size of the error**, in the same units as the stress (MPa).

$$
\text{RMSE}_i=\sqrt{\frac{1}{120}\sum_{j=1}^{120}\left(\hat\sigma_{ij}-\sigma_{ij}\right)^2}
$$

**How to compute it, in four steps** (for one curve):

1. take the error at each of the 120 points (prediction − simulation);
2. **square** each error;
3. take the **mean** of the squares;
4. take the **square root**.

**Why each step.**

- **Squaring** makes every error positive, so plus and minus errors cannot cancel, and it gives big errors more weight.
- **The square root** brings the answer back to MPa, so it can be compared with the stress.

**Illustration (not project data).** Errors of +1, −1 and +2 MPa: the plain average is 0.67 MPa (the −1 cancels part of the rest); the mean absolute error is 1.33 MPa; the squares are 1, 1, 4, their mean is 2, and RMSE = √2 ≈ **1.41 MPa**. RMSE is always at least as large as the mean absolute error, and larger when some errors are big.

**Our reported number** is the **average of the 37 curves' RMSEs = 0.439 MPa**, so each simulation counts equally. If all 4,440 test points are pooled into one RMSE instead, the result is 0.504 MPa, a little higher, because pooling lets the curves with the largest errors weigh more.

## Q29. Where is the model weakest, and why?

**Short answer:** at **30 °C and 10⁻⁴ s⁻¹** (mean error 0.80 MPa), because that condition had **only one training simulation**.

**Explanation.**

- The split was random by simulation (seed 42), not balanced by condition. By chance it put **8 of this condition's 9 simulations in the test set and only 1 in training**.
- With one example, the model must largely infer this condition from its neighbours (30 °C at the other two rates, and 100 °C at 10⁻⁴ s⁻¹). At 30 °C that is harder than usual, because the curves for different rates **cross** near 6 % strain.
- **The 8 worst test curves are all from this condition.** The model's error follows the amount of training data.
- Even so, its error is **still below 1 MPa**.

**Error by condition** (mean curve RMSE, MPa):

| T (°C) | Rate (s⁻¹) | Train / test cases | JC-PINN |
|---:|---:|---:|---:|
| 30 | 10⁻⁵ | 5 / 4 | 0.354 |
| 30 | 10⁻⁴ | **1 / 8** | **0.803** |
| 30 | 10⁻³ | 6 / 3 | 0.182 |
| 100 | 10⁻⁵ | 5 / 4 | 0.434 |
| 100 | 10⁻⁴ | 4 / 5 | 0.283 |
| 100 | 10⁻³ | 4 / 5 | 0.454 |
| 200 | 10⁻⁴ | 6 / 3 | 0.569 |
| 200 | 10⁻³ | 4 / 5 | 0.143 |

**Related point:** the hardest *hidden-group* case is case 60 (200 °C, 10⁻⁵ s⁻¹), the only simulation at its condition. When it is hidden, every model misses it (17.1 MPa for the JC-PINN, 42.4 for Equation 1 alone).

## Q30. Why is the plain MLP better on the test but worse at unseen conditions?

**Short answer:** the random test set **closely resembles the training data**, and a plain network is excellent at filling in between similar curves. When a whole condition is hidden, it has nothing close to copy, and the smoother JC-PINN does better.

**Explanation.**

- **Random test split:** almost every test curve has a near-twin in training (same temperature and rate, different density or G). Filling in between them is interpolation. MLP **0.143** against JC-PINN 0.439 MPa.
- **Hiding a whole temperature/rate group:** now the model must extrapolate. MLP **11.90** against JC-PINN **6.23** MPa. The pattern is not uniform: hiding 100 °C at 10⁻³ s⁻¹ gives 6.93 MPa for the MLP against 0.63 for the JC-PINN, but hiding 30 °C at 10⁻⁵ s⁻¹ gives 2.49 against 5.74 (the MLP is better there).
- **Background: the bias–variance trade-off.** A very flexible model (the MLP, with a weak weight penalty α = 0.001) follows fine detail but can swing wildly away from the data. A strongly regularised model (the JC-PINN, α = 1) is smoother: it gives up a little precision but behaves more sensibly at new conditions.
- **This was chosen on purpose:** the selection score was the *average* of an interpolation test and an unseen-condition test (Q44), so it rewarded a model that does both.

**Careful:** the control (Q23) shows the improvement at unseen conditions comes mainly from the training recipe, not from Equation 1.

---

# Part 7. Checking our inputs and choices

## Q31. The EP card has a yield stress of 251 MPa. Is that compatible with your ML model? What is the effect?

**Short answer:** **no.** Our model starts yielding at **136 MPa** and softens; the EP card starts at **251 MPa** and hardens. They describe **different materials**, so the EP run is only a reference.

**The two materials side by side.**

| | Our model (study point) | EP card ("AlSi10Mg – EP" in Workbench) |
|---|---|---|
| Condition | 100 °C, 10⁻⁴ s⁻¹, φ = 4 % | not recorded (stiffness given at 25 °C) |
| Starting yield stress | **136.06 MPa** | **251.45 MPa** (about 1.85 times ours) |
| After yield | **softens**, to 75.41 MPa at 10 % strain | **hardens**, to 524.3 MPa at 7 % plastic strain |
| Young's modulus | 65,279 MPa | 76,600 MPa |
| Source | our locked model | no recorded source |

**Effect on the bracket.**

- **Stiffness:** 140.8 (EP) against 120.0 kN/mm (ours), only because of the different Young's modulus.
- **Strength:** EP reaches 220.5 kN at 2 mm and is still rising; ours peaks at 100.5 kN and falls.
- **Where the largest plastic strain ends up:** at the R10 fillet for EP, at the loaded bore for ours. Ours first yields at the fillet, at UY = 0.55 mm on the 5 mm mesh. The elastic stress is highest there, so the EP card should also yield there first, but that was not recorded separately.
- **How much plastic strain:** about 0.012 for EP against 0.12 for ours at 2 mm.

**A likely reason for the different locations:** hardening spreads plasticity, so EP's plastic strain stays highest at the fillet, where the stress concentration is. Our softening material concentrates the strain where it localises, at the loaded half of the bore (Q14).

**Conclusion:** the EP run does **not** validate our model; it shows the three decks behave alike apart from the material. It was still useful as a **hardening reference** in the mesh study, where it proved that the mesh dependence comes from our softening (Q14).

## Q32. The elastic run shows 690 MPa. Is that reasonable?

**Short answer:** **no**, not physically. A purely elastic material never yields, so its stress keeps climbing in proportion to the load. Real AlSi10Mg would have yielded long before.

**Explanation.**

- An elastic run assumes σ = Eε forever. At the full 2 mm push the force is 281.5 kN and the highest element von Mises stress is 690 MPa: about **5 times our yield stress** (136 MPa) and above even the EP card's highest value (524 MPa).
- **It is still useful below yield.** Because it is linear, every result is proportional to the load, so one run gives the stiffness (**140.8 kN/mm**) and the **stress per kN of load** at every point. At the R10 fillet that is **3.788 MPa per kN** (von Mises) and 4.14 MPa per kN (largest principal stress).
- That is how we estimated the load at which the fillet first yields: **136.06 ÷ 3.788 = 35.9 kN**. This load is used in the critical-flaw-length check (Q38). (In the USERMAT run itself the first plastic strain appears at UY = 0.55 mm, Q25.)

**Careful:** at the corners of the fully fixed mounting faces, an elastic model's stress is theoretically infinite (a **singularity**): it keeps rising as the mesh is refined. Such points are excluded when reading stresses; the R10 fillet is the highest *real* stress feature.

## Q33. Is temperature variation included in the FE calculation?

**Short answer:** **no.** All bracket runs are at a **fixed 100 °C**, and the strain rate is fixed at 10⁻⁴ s⁻¹.

**Explanation.**

- Temperature is a fixed USERMAT input (constant 1 = 100 °C, with switch constant 6 = 0). There is **no heat analysis**, no thermal expansion and no heating from plastic work.
- The USERMAT *could* read the temperature from an analysis (constant 6 = 1), so a thermal analysis could feed it a temperature field. But its thermal tangent terms are zero, so it is not suitable for a fully coupled thermal–structural step.
- **Temperature was studied in the material model** (30–200 °C). A hot bracket would be much weaker: at 10⁻⁴ s⁻¹ the stress at large strain is about 73 % lower at 200 °C than at 30 °C (Q24).

**How it could be added:** run a thermal analysis for the service temperatures, pass the temperature field to the structural analysis, and let the USERMAT read it (constant 6 = 1), keeping within 30–200 °C where there are data.

## Q34. Was symmetry used to reduce the model?

**Short answer:** **no.** We modelled the whole bracket. It is not symmetric in its main plane; it is symmetric through its thickness, so a half-thickness model would have worked, but we kept the team's full mesh.

**Background: when can you use symmetry?** Only when the **geometry, supports, loads and material are all symmetric** about a plane. Then you model one half and put a symmetry condition on the cut (no displacement through the plane), halving the model.

**Our bracket.**

- **In its main (x–y) plane: not symmetric.** It has two different arms, one fillet, and the load acts on one side of the bore.
- **Through its 40 mm thickness: symmetric.** It is a straight extrusion, the mounting faces are fixed through the whole thickness, and the bore load is uniform through the thickness. So a half-thickness model (20 mm, with no z-displacement on the mid-plane) would have worked. We kept the full model from the team's mesh; it is cheap anyway (46 s per run).
- **We did use the extrusion** for the crack study: a **2D slice in plane strain** (Q36). *Background:* plane strain (no strain through the thickness) suits thick bodies where the material cannot contract freely through the thickness; plane stress suits thin plates.

## Q35. Why push only the upper half of the bore, and why use a displacement instead of a force?

**Short answer:** a pin can only **push**, so it loads only the half of the hole it presses into. A displacement lets the solver follow the force **after** the peak, which a force cannot do.

**Why the upper half.**

- A pin in a hole transmits load by pressing (bearing) on the side it moves towards. On the other side a **gap opens**: contact can push but not pull.
- The pin load acts **upwards** (+Y), so it presses only on the upper half. Loading the whole hole would wrongly *pull* on the lower half and spread the force over twice the area.
- The team's first file pushed the whole bore sideways (UX = −2 mm). On 18 Nov the user corrected it from the load figure to **UY = +2 mm on the upper half**, and **every bracket study was re-run** (14 runs). The old results (for example a 190.4 kN peak) are superseded. Under the upward load the bracket bends, so it is about 4.6 times more flexible than under the old sideways load.
- A more exact model would include the pin itself with contact elements.

**Why a displacement.**

- **No real service force is known** for this bracket, so we imposed a displacement and read the force. It is a way to load the model, not a service load.
- **Displacement control can pass the peak.** Under force control the solver must find a state that carries each requested force; beyond the peak no such state exists, so the solution fails at the peak. Under displacement control we increase the displacement, and the force is allowed to go **down**. *Picture:* pulling a weakening spring by hanging weights on it, it gives way suddenly at its peak; pulling it by turning a screw, you can watch the force fall.
- (Special "arc-length" methods can also pass a peak under force control; they were not needed.)

---

# Part 8. Critical flaw length (CL)

## Q36. What is CL, and how did you find it?

**Short answer:** CL (critical flaw length) is the **longest crack the bracket can carry without breaking** at a given load. We found that it is **longer than 30 mm**, the longest crack we modelled, at the 35.9 kN limit load.

**Background: why CL matters (damage tolerance).** Every real part contains flaws: in printed metal, pores, lack-of-fusion voids and rough surfaces; in service, cracks can start and grow. **Damage tolerance** asks: how long can a crack become before the part can no longer carry the load it must carry? That length is the critical flaw length. A higher load or a lower toughness gives a shorter CL. Inspection intervals are then set so that a crack is found well before it reaches CL.

**How we found it, step by step** (post-hoc, 20 Nov, locked model unchanged):

1. **Load: 35.9 kN**, the load at which the fillet first yields, used as the limit load (Q38).
2. **Crack:** a through-thickness edge crack at the **R10 fillet** (the highest real stress, the "hot spot"), running perpendicular to the largest tension, modelled in a 2D plane-strain slice, with lengths from 1 to 30 mm.
3. **Crack driving force K~I~:** how hard the load pulls the crack tip open, computed by FE for each length (Q39).
4. **Collapse load:** the largest load the cracked bracket can carry before the metal around the crack gives way, computed with our USERMAT for each length and porosity (Q40).
5. **Failure check:** the BS 7910 **failure assessment diagram** (FAD), which combines the fracture check and the collapse check (Q41).
6. **Result:** no crack up to 30 mm fails, at any porosity (0, 4, 7.85 %), for any toughness in the band 36–50 MPa√m. So **CL > 30 mm**.

**Careful:** "> 30 mm" is a **lower bound**, not a value (Q43).

## Q37. What is K~mat~, and how was it chosen?

**Short answer:** K~mat~ is the material's **fracture toughness**: the crack-tip loading (stress intensity) it can survive before the crack runs. We **did not measure it**; we took values from published tests on printed AlSi10Mg: 36, 40 and 50 MPa√m.

**Background: fracture toughness.**

- A crack concentrates stress at its tip. The strength of that concentration is measured by the **stress intensity factor K** (Q39). When K reaches the material's toughness, the crack runs and the part breaks.
- Toughness is measured on a **pre-cracked specimen** (for example a compact-tension block) loaded until the crack runs, following a standard such as **ASTM E399**. Under thick, constrained (plane-strain) conditions the value is called **K~IC~**. The unit is MPa√m.
- Printed metals are **anisotropic**: toughness depends on the build direction and scan strategy, so published values vary.

**Published values for printed AlSi10Mg.**

| Source | Notes | K (MPa√m) |
|---|---|---|
| Hitzler et al. (2019) | ASTM E399, six build orientations | 40–60 |
| AlRedha et al. (2021) | compact-tension, three orientations (not fatigue pre-cracked) | 35.9 / 40.5 / 49.8 |
| Paul et al. (2021) | several scan strategies; strongly anisotropic | about 20–30 |

**What we used:** **36, 40 and 50 MPa√m**, the same at every porosity, reported as a band (decision F1). No published relation between toughness and porosity was found for this alloy, so we did not invent one.

**Sensitivity:** if the toughness were as low as **20** MPa√m (the low end reported by Paul et al., outside our band), CL at 35.9 kN would drop to about **23.4–23.5 mm**. At 25 MPa√m and above, CL is still beyond 30 mm.

**Careful:** these are literature values, not our measurements.

## Q38. Why 35.9 kN?

**Short answer:** it is the load at which the bracket **first starts to yield** at its most highly stressed spot, the R10 fillet. No real service load was known, so this "capability-based" load was used as the limit load.

**Background: aircraft load rules** (14 CFR Part 25, the US rules for transport aircraft):

- **Limit load** = the largest load expected in service.
- **Ultimate load** = 1.5 × limit load (the factor of safety, §25.303).
- **Fitting factor 1.15** for fittings such as brackets (§25.625).
- **Damage tolerance (§25.571(b)):** a **cracked** structure must still carry the **limit load**, with no extra 1.5 factor. So the right load for a crack check is the limit load itself.

**Where 35.9 kN comes from.** With no wing-loads analysis, we took the **largest limit load the bracket itself can carry**, the smaller of two limits:

$$
P_L=\min\left(\frac{\sigma_y}{k_{vm}},\ \frac{P_{peak}}{1.5\times1.15}\right)=\min\left(\frac{136.06}{3.788},\ \frac{100.5}{1.725}\right)=\min(35.9,\ 58.3)=\mathbf{35.9\ kN}
$$

- **First yield:** 136.06 MPa (our yield stress at the study point) divided by 3.788 MPa per kN (the elastic stress per kN at the R10 fillet, Q32) = 35.9 kN.
- **Ultimate check:** the bracket's peak 100.5 kN divided by 1.5 × 1.15 = 58.3 kN.
- The first-yield limit is lower, so **35.9 kN controls**: it means "the R10 fillet just reaches yield".

**Loads used in the check.**

| Load | kN | Role |
|---|---:|---|
| Limit load (§25.571(b)) | **35.9** | the load for CL |
| Limit × 1.15 fitting factor | **41.3** | conservative extra check: still safe |
| Ultimate, 1.5 × limit | 53.9 | not the damage-tolerance load; sensitivity only |

**Two checks of the load.**

- **Mesh:** on the finer mesh, the same estimate gives about **28.5 kN** (where that highest stress sits was not recorded). A lower load only makes CL **longer**, so 35.9 kN is on the safe side for CL.
- **Porosity:** with G coupled to porosity, the first-yield load falls slightly: 36.25 / 35.82 / 35.43 kN at φ = 0 / 4 / 7.85 % (−2.3 %).

**Careful:** 35.9 kN is a **capability bound, not a service load**. And never change the load just to make CL fall inside the modelled crack range; that would choose the input from the answer.

## Q39. What is crack driving force (K~I~)? What is k(a)?

**Short answer:** K~I~, the mode I **stress intensity factor**, measures **how hard the load pulls the crack tip open**. k(a) is K~I~ per kN of load, for a crack of length a.

**Background.**

- **Mode I** is opening: the load pulls the two crack faces apart, perpendicular to the crack. (Mode II is sliding, mode III tearing.) Our fillet crack is loaded in mode I.
- Near the tip of a crack in an elastic body, the stress rises as $K_I/\sqrt{2\pi r}$ (r = distance from the tip). Every crack has this same *shape* of stress field; **K~I~ sets its strength**. That is why one number, K~I~, can be compared with one material number, the toughness.
- The handbook formula is

  $$
  K_I=Y\,\sigma\sqrt{\pi a},
  $$

  where σ is the stress that **opens** the crack (the largest principal stress normal to it, not von Mises), a the crack length and Y a geometry factor (about 1.12 for a small edge crack). K~I~ rises with the stress and with the **square root** of the crack length.

**In our project.**

- The bracket's shape (a crack at a fillet in a bending boss) is too complex for a handbook Y, so we **calculated K~I~ with FE**: quarter-point elements at the tip (Q13), and the **interaction integral** (ANSYS `CINT`), an energy-type integral taken on 6 rings (contours) around the tip. The contours agree within 0.3 %, which checks the result.
- In a linear elastic body K~I~ is proportional to the load, so each crack length needs only **one** small elastic run. Dividing by the load gives **k(a) = K~I~/P**. k(a) does not depend on Young's modulus, so it does not depend on porosity.

| a (mm) | 1 | 2 | 4 | 8 | 16 | 25 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| k (MPa√m per kN) | 0.199 | 0.245 | 0.289 | 0.341 | 0.439 | 0.543 | **0.577** |

**Example:** a 30 mm crack at 35.9 kN gives K~I~ = 0.577 × 35.9 = **20.7 MPa√m**, well below the lowest toughness used, 36.

## Q40. What is the collapse load?

**Short answer:** the **largest load the cracked bracket can carry** before the metal around the crack gives way (yields through), even if the crack itself does not run.

**Background.** A cracked part can fail in two ways. In **fracture** the crack runs (controlled by K~I~ and the toughness). In **plastic collapse** the remaining uncracked section (the ligament) yields right across, so the part cannot take more load. A longer crack leaves a smaller ligament, so the collapse load falls. Collapse load is usually estimated from the yield strength with formulas; we calculated it directly.

**In our project.**

- For each crack length and each porosity (0, 4, 7.85 %, with G coupled by D5), we ran our **USERMAT** on the cracked 2D model, pushed the bore up to 2 mm, and took the **peak force** (scaled by the 40 mm thickness). Where the force rose again after a first fall, the second peak was also assessed.
- **Results:** about **86–93 kN** for cracks up to 20 mm, then a drop to about **50 kN at 30 mm**, because little metal is left. Porosity lowers it slightly: at 30 mm, 52.1 / 51.0 / 50.0 kN at 0 / 4 / 7.85 %.
- Because our material softens, these peaks scatter by about ±3 % (for example, 1–2 mm cracks came out slightly above the uncracked value).

**Careful:** the 2D model's uncracked peak (88.0 kN) is 12.4 % lower than the 3D model's (100.5 kN). A lower collapse load is **conservative** for CL.

## Q41. What is the failure assessment diagram (FAD)?

**Short answer:** a chart that checks **two ways of failing at once**: the crack running (fracture) and the metal giving way (collapse). A point inside the curve is safe; on the curve, the part fails.

**Background: why one check is not enough.** A purely brittle part fails when K~I~ reaches the toughness (linear elastic fracture mechanics, LEFM). A purely ductile part fails when its ligament collapses. Real metal parts are in between: yielding near the crack makes fracture happen *earlier* than LEFM predicts. The FAD handles that interaction.

**The two ratios.**

$$
K_r=\frac{K_I}{K_{mat}}=\frac{k(a)\,P}{K_{mat}}\ \ \text{(how close to fracture)},\qquad
L_r=\frac{P}{P_C}\ \ \text{(how close to collapse)}
$$

**The curve** (BS 7910, Option 1):

$$
f(L_r)=\left(1+\tfrac12L_r^2\right)^{-1/2}\left[0.3+0.7\,e^{-\mu L_r^6}\right],\qquad \mu=\min\left(0.001\,\frac{E}{\sigma_y},\ 0.6\right)
$$

Plot the point (L~r~, K~r~). **Inside the curve = safe; on the curve = failure.** At the top left (L~r~ near 0) the curve is at K~r~ = 1, which is plain LEFM; it bends down as yielding grows. We cut the curve off at L~r~ = 1, because a softening material carries no load beyond its peak.

**Worked example: the weakest case** (30 mm crack, φ = 7.85 %, K~mat~ = 36 MPa√m), at the limit load 35.9 kN:

1. K~I~ = 0.5774 × 35.9 = 20.73 MPa√m, so **K~r~ = 20.73/36 = 0.58**.
2. Collapse load P~C~ = 49.96 kN, so **L~r~ = 35.9/49.96 = 0.72**.
3. μ = min(0.001 × 62,015/134.20, 0.6) = 0.462, so the curve at L~r~ = 0.72 is **f = 0.85**.
4. 0.58 < 0.85: the point is **inside the curve. Safe.**
5. Raising the load until the point reaches the curve gives failure at **44.8 kN**, a reserve of 44.8/35.9 ≈ **1.25** times the limit load. That is the lowest reserve of all cases.

**Why not a simple K = K~IC~ check?** At our yield stress (about 136 MPa) the plastic zone at a crack tip would be about 3–31 mm for K = 20–60 MPa√m, as large as the cracks themselves, so LEFM alone is not valid. The FAD stays valid when the metal yields; a simple K = K~IC~ check does not.

## Q42. Why did you test several crack lengths?

**Short answer:** CL is the **answer** we are looking for, so we had to try many lengths and see where the bracket stops coping.

**Explanation.**

- **Each crack length is a different shape**, so it needs its own FE runs: one elastic run for k(a) and one USERMAT run per porosity for the collapse load.
- **Lengths used: 1, 2, 4, 6, 8, 12, 16, 20, 25 and 30 mm,** closer together at small lengths, where K~I~ changes fastest. The crack line leaves the section at about 39 mm, so 30 mm is near the practical maximum.
- **For each length we found the failure load** P~f~(a) from the FAD. Plotting P~f~ against a gives the **residual-strength curve**: it falls as the crack grows. CL is the length where this curve drops to the required load, 35.9 kN.

**Residual strength** (K~mat~ = 40 MPa√m, kN):

| a (mm) | 0 | 8 | 16 | 25 | 30 |
|---|---:|---:|---:|---:|---:|
| φ = 0 % | 89.26 | 83.48 | 72.98 | 57.96 | 47.79 |
| φ = 7.85 % | 87.27 | 81.86 | 72.02 | 56.94 | 46.85 |

The curve **never dropped as low as 35.9 kN** within 30 mm (the weakest case of all bottoms out at 44.8 kN), hence **CL > 30 mm**.

**Sensitivity above the limit load** (not design loads; K~mat~ 40, φ = 0 %): at 50, 60, 70 and 80 kN, CL would be about 28.9, 23.9, 18.2 and 10.7 mm. This shows how CL shortens as the load rises, and that porosity shortens it slightly (at 80 kN, 10.66 → 9.52 mm from φ = 0 to 7.85 %).

## Q43. What does "CL > 30 mm" really mean?

**Short answer:** **every crack we tried, up to 30 mm, survived the load.** We know CL is longer than 30 mm, but not its exact value.

**Explanation.**

- **It is a lower bound, not a number.** To find the exact CL we would need longer cracks, but the crack leaves the section at about 39 mm, so there is little room left.
- **The bracket is limited by yielding, not by cracking.** The limit load (35.9 kN) is the load at which the *uncracked* bracket first yields, and even a 30 mm crack carries 1.25 times that load. So the bracket starts to yield long before any modelled crack becomes critical.
- **It is a one-time static check, not a fatigue check.** Under repeated flight loads, a much shorter crack could grow slowly, cycle by cycle, until it reaches a critical size. Fatigue crack growth was not assessed.
- **Its other limits:** a 2D model, a capability-based load (not a service load), literature toughness with no porosity dependence, and no experimental validation. The 2D model gives a fillet tension 5 % lower than 3D (not conservative), but even with every K~I~ raised by 5.2 % the weakest case still holds 43.3 kN, above 41.3 kN.

**What would turn the bound into a value:** a real service load from a wing-loads analysis, measured toughness against porosity, and a 3D crack model with a mesh-converged limit load.

---

# Part 9. How we built and tested the ML model

## Q44. How did you split the data, and why by simulation?

**Short answer:** **36 simulations for training and 37 for testing**, chosen at random (seed 42). Each whole curve stays on one side, so the test cannot contain near-copies of training points.

**Background: data leakage.** A test is honest only if the test data are truly new to the model. If test points are almost copies of training points, the model can score well just by "remembering", and the test looks falsely easy. This is called **leakage**.

**Why split by simulation, not by point.** Each curve has 120 points about 0.00084 apart in strain, and neighbouring points are almost identical. If points were split at random, every test point would have a nearly identical neighbour in training, from the **same simulation**. Splitting by **whole simulations** keeps every test curve unseen.

**In our project.**

- 73 simulations: **36 training (4,320 points), 37 test**, random by simulation with seed 42 (set by the instructor, decision S2).
- 4,320 training points come from only **36 independent simulations**: they are not 4,320 independent experiments.
- Inside the training set, the model was chosen with two more tests: **3-fold case cross-validation** (hide a third of the training curves, train on the rest, predict them) and **9 group holdouts** (hide every training curve of one temperature/rate combination at a time). The selection score was the average of the two, so the chosen model had to interpolate **and** generalise.
- Because the split was random, not balanced, one condition (30 °C, 10⁻⁴ s⁻¹) got only 1 training case (Q29).

## Q45. Why resample every curve to 120 points?

**Short answer:** so that **every simulation counts equally** in training and in the error.

**Explanation.**

- The raw curves have very different lengths: **100,000 rows** at 10⁻⁵ s⁻¹, 10,000 at 10⁻⁴ and 1,000 at 10⁻³ (about 2.2 million rows in all).
- Without resampling, the 19 slow simulations (26 % of the cases) would supply 1.9 million rows, about **86 % of all rows**, and would dominate training. The fast cases would hardly count.
- So every curve was **linearly interpolated** onto the same **120 strains, from 0.0002 to 0.0999** (decision S4). Even the shortest raw curve has 1,000 rows, many more than the 120-point grid, so linear interpolation follows the curves closely.
- With every curve on the same strains, every simulation carries the same weight, and curves can be compared point by point.

## Q46. What is "the lock", and why is it important?

**Short answer:** we **saved and fingerprinted** the final model **before** opening the test data, so we could not tune it on the test. Then it was tested once.

**Background: why tests must be protected.** If you look at test results and then change the model, even a little, the test has become part of training. The score is then optimistic: it no longer tells you how the model does on truly new data.

**What we did.**

1. The selected setting was refitted on all 36 training cases (five copies).
2. The model file (`equation.json`) and its **SHA-256 fingerprint** were written to `selection_lock.json` **before** any test file was read. *Background:* SHA-256 turns a file into a 256-bit code; changing even one digit of one weight changes the code completely. So anyone can check that the tested model is exactly the locked one (`scripts/verify_jc_pinn.py` does).
3. The 37 test cases were then read and scored **once**. Nothing was changed afterwards.
4. Corrections go in `ERRATA.md`, never into the locked files, so the fingerprint still matches.
5. Later experiments (the control, the improvement screen) used training data only and are labelled post-hoc. The user decided to submit the locked model unchanged (decision A3).

**Honest note:** the test cases had been looked at in earlier project stages (before 7 Nov), so the test is **not fully blind**, even though none of them was used to fit or select the JC-PINN.

## Q47. Why train five copies (an ensemble)?

**Short answer:** to average out the randomness of training and get a **more stable** answer.

**Explanation.**

- **Where the randomness comes from:** each network starts from random weights (set by its seed), and training finds a good solution, not *the* single best one. Different starting points give slightly different models.
- **Averaging helps** because the copies' small errors partly cancel.
- **How we average:** five copies (seeds 0–4), combined by the **geometric mean**, which is the ordinary average of the logarithms:

  $$
  \hat\sigma=\exp\left(\frac15\sum_{k=1}^{5}\ln\hat\sigma_k\right).
  $$

  It suits our model, which works in log space, and keeps the stress positive. (Example: copies at 100 and 121 MPa give a geometric mean of 110 MPa and an ordinary mean of 110.5 MPa.)
- **Each copy has its own network and its own Equation 1 constants;** five copies have 1,960 trainable numbers in all.

**Results on the test set.**

- The five copies alone score 0.390 to 0.478 MPa. The ensemble (**0.439**) is better than **four of the five** and better than their average (0.453).
- The copies agree closely: their typical spread is about **0.1 MPa** (mean standard deviation 0.104 MPa).

**Careful:** the spread shows how much the copies agree. It is **not** a calibrated uncertainty or an error bar on the true answer.

## Q48. What does λ = 0 mean? What are collocation points?

**Short answer:** λ is the weight of the **physics penalty** in the training loss. λ = 0 means that penalty is **switched off** in the final model. Collocation points are extra input points where the model was asked to follow Equation 1; they have no data.

**Background: the PINN loss.**

$$
\mathcal L=\underbrace{\text{data error}}_{\text{fit the simulations}}+\lambda\,\underbrace{\text{physics residual}}_{\text{obey the equation at collocation points}}+\underbrace{\text{weight penalty}}_{\alpha=1}
$$

The physics residual is measured at **collocation points**: input combinations where no measurement is needed, only the requirement "obey the equation here". This lets physics guide the model where there are no data.

**In our project.**

- **4,096 collocation points**, spread evenly (a Sobol sequence) over the whole planned input box, including **30–300 °C**, where there are no data above 200 °C.
- **Two kinds of residual were tested:** "level" (stay close to Equation 1 itself) and "trend" (have the same slopes with respect to temperature, rate, density and G as Equation 1, but leave the curve shape free).
- **14 settings** (no penalty; level with λ = 10⁻³, 10⁻², 10⁻¹; trend with λ = 10⁻⁴, 10⁻³, 10⁻²; each with frozen or jointly trained constants) were compared **on training data only**: 504 fits in all.
- **No penalty (λ = 0, joint constants) scored best** (score 4.166, against 4.416 for the weakest trend penalty). Every stronger penalty was worse.

**Why the penalty did not help:** Equation 1 is about 10 % off in level and has the wrong curve shape at hot or slow conditions. Pulling the model towards it moves the predictions away from the simulations. A physics penalty helps only when the equation is right where the data are missing.

**What is still "physics" at λ = 0:** the Equation 1 backbone and the zero start (Q20). No penalty acts at the collocation points, so above 200 °C nothing constrains the model except the backbone and the smoothness of the network (Q49).

## Q49. Is the model valid above 200 °C?

**Short answer:** **no.** There are no data above 200 °C, so anything the model says there is an unchecked guess.

**Explanation.**

- The data were planned at 30, 100, 200 and 300 °C, but **none of the 300 °C simulations exists**, and no more data will be added (decision D3).
- With λ = 0, no physics penalty acts there either. Only the Equation 1 backbone and the smooth network shape the answer.
- **The model still gives a curve at 300 °C** (at the study point at 10⁻⁴ s⁻¹: 67.60 MPa falling to 4.28 MPa). It looks plausible, but nothing supports it.
- **Evidence that it is unreliable there:** in a check of the signs of the model's slopes, no point between 30 and 200 °C had a wrong sign, but between 200 and 300 °C, 2.5 % of points had the stress *falling* with density (the wrong way).
- **The USERMAT flags it** (flag 4, Q6), so any FE result that uses it is visibly marked.
- Two notes inside the locked files say 200–300 °C follows Equation 1 "through the physics term". They were written before λ = 0 was chosen, so they overstate it; the correction is in `ERRATA.md`.

---

# Part 10. Alternatives, limits and next steps

## Q50. Suggest an alternative ML model or approach for a porosity-sensitive material law.

**Short answer:** several options would work; choose by what you need: uncertainty (Gaussian process, Bayesian network), curve shape (a network that predicts the whole curve), loading history (a recurrent network), or real pore physics (CT-based simulations, or a Gurson model with ML-fitted constants).

**The options, with what each brings.**

- **Gaussian process regression.** A smooth, flexible model that also gives **error bars** (it says where it is unsure). It works well with small data such as our 73 curves. Its cost grows quickly with the number of points, so the curves would need thinning.
- **A network that predicts the whole curve shape.** Compress each 120-point curve into a few "shape modes" (principal component analysis, PCA) and train a network to predict the mode weights from (T, rate, density, G). It learns directly how the *shape* changes with condition, which is exactly what Equation 1 cannot do (Q19), and always gives smooth curves.
- **A recurrent network (RNN/LSTM).** It reads the loading history step by step, so it can handle loading that goes up and down (unloading, cyclic loads), where history matters. Our data are one-way pulls, but a real bracket in service sees repeated loads.
- **Real-pore simulations (from CT) + ML.** Scan printed material with CT, simulate small volumes with the actual pores, and train the ML law on their averaged response, with pore statistics (size, shape, spacing) as inputs. This brings in stress concentration and pore shape, which our homogenised model misses (Q12).
- **Gurson porous-plasticity model with ML-fitted constants.** In the Gurson (Gurson–Tvergaard–Needleman) model the void fraction is a state variable: it grows under tension, makes yielding depend on pressure, and leads to failure when voids join. ML (or ordinary fitting) can calibrate its constants from CT-based simulations or tests.
- **An ensemble or Bayesian neural network.** Gives an estimate of uncertainty, which matters when the result is used for safety decisions.

**A good exam answer** names one, explains what it adds, and links it to a weakness of our model, for example: "a Gurson-type law with void fraction from CT, because our model has no pores, no stress concentration and no void growth."

## Q51. What are the main limits of your project?

**Short answer:** the model matches **simulations**, not real experiments, and some results depend on assumptions (porosity–stiffness relation, load, toughness) or on the mesh.

**Each limit and what it means.**

| Limit | What it means |
|---|---|
| **The test was not fully blind** | The 37 test cases were looked at in earlier project stages, though none was used to fit or select the JC-PINN. |
| **Simulations, not experiments** | We match the supplied simulations. **Nothing is validated by experiment**: not the model, not the bracket. |
| **Units user-confirmed; generator undocumented** | °C, s⁻¹, MPa, kg/m³ were confirmed by the user, but we never saw documentation of how the data were made, or why every curve softens. |
| **Nothing validated above 200 °C** | No data there; the USERMAT flags it. |
| **Porosity's stiffness effect is assumed** | G = 25300(1 − φ) is the stiffest possible rule, so porosity results are a lower estimate. |
| **After-yield results depend on the mesh** | The material softens and the model has no regularisation, so the peak and the falling branch are not a converged strength. |
| **CL is a bound** | CL > 30 mm, from a 2D model, at a capability-based load (not a service load), with literature toughness and no toughness–porosity relation. Static only, no fatigue. |
| **FE scope** | One temperature and rate (100 °C, 10⁻⁴ s⁻¹), an imposed displacement, small strain, uniform porosity. |
| **Weak spot** | The model is weakest where training data are scarce (30 °C, 10⁻⁴ s⁻¹: one training case). |

## Q52. What would you do next?

**Short answer:** replace the assumptions with measurements and fix the mesh problem.

**The steps, and what each would fix.**

1. **Measure how stiffness falls with porosity** (G against φ, for example by ultrasound or tensile tests on printed samples of known porosity). This replaces the assumed upper-bound rule D5, so the porosity effect becomes a real estimate instead of a lower one.
2. **Add a length scale to the softening** (crack-band, nonlocal or gradient regularisation, Q16). Then the peak and the falling branch would converge with the mesh and could be read as a strength.
3. **Get a real service load** (from a wing-loads analysis), **measured toughness against porosity**, and a **3D crack model**. Together these would turn "CL > 30 mm" into an actual number.
4. **Do a fatigue check:** flight loads repeat, so the real question for an aircraft bracket is how fast a crack grows per cycle and how long it takes to reach CL.
5. **Test real printed parts:** tensile tests at the data's temperatures and rates, and a bracket test. This would be the first **validation** of the model and the FE results.

---

## Quick numbers to remember

| | |
|---|---|
| Data | 73 simulations (36 train / 37 test); 120 points per curve |
| Equation 1 (calibrated) | A 148.77, B 526.23, n 0.828, C 0.0292, m 1.113, q 0.717, r = 0 |
| Test error | **0.439 MPa** (R² 0.99952; 94.9 % within ±1 MPa); 17× better than Equation 1 alone (7.37) |
| Unseen conditions | JC-PINN **6.23**, plain MLP 11.90, control 5.63 MPa |
| USERMAT check | 2 × 10⁻¹⁵ offline; **1.2 × 10⁻⁵ MPa** in ANSYS |
| Study point | 100 °C, 10⁻⁴ s⁻¹, φ = 4 %, G = 24541 MPa, E = 65,279 MPa; yield 136.06 → 75.41 MPa |
| Bracket | stiffness 120.0 kN/mm; peak **100.5 kN** at 1.15 mm, then 86.3 kN at 2 mm |
| Porosity on the bracket | density only **−0.17 %**; with G coupled **−3.38 %** (stiffness −7.85 %) |
| Mesh 5 → 2.5 mm | stiffness −0.11 %, peak **−9.8 %** |
| CL | **> 30 mm** at 35.9 kN (toughness 36–50 MPa√m); weakest case fails at 44.8 kN |
