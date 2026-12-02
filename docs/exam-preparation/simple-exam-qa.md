# Simple exam Q&A: our project in plain words

**Team 8 · ME5127 · prepared 2 December 2026**

These are the questions most likely to come up about **our** project, in the order the sample paper's trend suggests (most likely first). Every answer starts with **"In short"**, then gives a few simple points. The numbers are from our saved results.

> **A word about names:** the exam may say **UMAT**. That is Abaqus's name. We used **ANSYS**, where the same thing is called **USERMAT**. If a question says UMAT, write: *"In our project it is an ANSYS USERMAT, the ANSYS version of a UMAT."*

---

## Part 1. The user material (USERMAT): every team got a question on this

### Q1. What is a USERMAT, and why did we need one?

**In short:** a USERMAT is a small Fortran program that tells ANSYS how our material behaves. We needed it so that ANSYS could use **our ML model** as the material of the bracket.

- ANSYS calculates stresses at thousands of points inside the bracket (the **integration points**).
- At each point, at every step, ANSYS asks the USERMAT: *"here is how much the material was stretched; what is the new stress?"*
- The USERMAT answers with three things: **the new stress**, the **material Jacobian** (Q2), and some **saved values** (plastic strain, flags).
- Ours is `umat/jc_pinn_usermat3d.F`. It was written automatically from the locked model's numbers, so it *is* our model, not a copy fitted again.

### Q2. What is the material Jacobian? How is it calculated and where is it used?

**In short:** the Jacobian tells ANSYS **how much the stress changes when the strain changes a little**. ANSYS uses it to find the balance of forces quickly.

- **What it is:** a 6×6 table of "change in stress ÷ change in strain". In ANSYS it is called **`dsdePl`** (in Abaqus, `DDSDDE`).
- **How it is calculated:**
  - If the material is still **elastic** (springy), it is just the elastic stiffness, from G and ν = 0.33 (ν is assumed; it is not in the data), so E = 65,279 MPa.
  - If the material is **yielding**, we use the **consistent tangent**: the exact slope of our own stress-update step. It includes the slope of our flow curve, H (Q3).
- **Where it is used:** ANSYS solves the whole bracket with **Newton–Raphson** (guess, check the error, correct, repeat). The Jacobian is the "slope" in that method. A correct Jacobian means few iterations; a wrong one means slow or failed solving.
- **Checked:** our Jacobian matches a numerical check to 1 part in 10¹⁰.

### Q3. What is Et in your USERMAT code?

**In short:** Et is the **tangent modulus**, the slope of the stress–strain curve after yielding. Our code uses the closely related **H**, the slope of stress against *plastic* strain.

- The two are linked by: **Et = E·H / (E + H)**.
- Our H is calculated **exactly** (by the chain rule) from our JC-PINN model, not by guessing with small steps.
- **Our H is negative**, because our material **softens** (stress goes *down* as it is stretched). At the study point the average H ≈ −608 MPa.
- **Where it is used:**
  1. inside the USERMAT, to find how much plastic strain happens in a step (Q5);
  2. inside the Jacobian (Q2), which ANSYS uses to solve the bracket.

### Q4. How did we put the ML model into the USERMAT? (Draw a flowchart.)

**In short:** we saved the trained model's numbers, a script wrote them into Fortran, and ANSYS calls that Fortran at every point of the bracket.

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

### Q5. What is return mapping (radial return)?

**In short:** first pretend the step is purely elastic. If the stress comes out **above** the yield stress, **pull it back** onto the yield limit, and count the extra stretch as plastic strain.

- Step 1: trial stress = old stress + elastic stiffness × strain step.
- Step 2: if the trial (von Mises) stress ≤ the yield stress, the step is elastic. Done.
- Step 3: otherwise, solve one equation for the plastic strain Δp:
  **trial von Mises stress − 3G·Δp = yield stress at the new plastic strain.**
- It is solved by Newton's method, with a safety net. If it still fails, the USERMAT sets **`keycut = 1`** and ANSYS retries with a smaller step.
- "Radial" means only the shape-changing (deviatoric) part of the stress is scaled down, keeping its direction; the pressure (hydrostatic) part is unchanged.

### Q6. What do the saved state variables and "flags" mean?

**In short:** the USERMAT remembers four values at each point. One of them is a warning flag that says when we are outside our data.

- SVAR1 = plastic strain; SVAR2 = current yield stress; SVAR3 = **flag**; SVAR4 = number of iterations.
- **Flag values** (they add up):
  - **1** = plastic strain beyond 0.0999, the end of our data (the stress is then held constant);
  - **2** = temperature below 30 °C or above 300 °C, or rate, density or G outside the data range;
  - **4** = temperature between 200 and 300 °C (no data there). So 250 °C alone gives flag **4**, not 2 or 6.
- We **flag rather than block** extrapolation, so anyone reading the results can see where the model is guessing.

### Q7. How do you know the USERMAT works correctly?

**In short:** we tested it in two ways, and it matched the original model almost perfectly.

- **Offline test (no ANSYS):** the Fortran matched the Python model to **2 × 10⁻¹⁵** (just rounding error). The slope and the Jacobian also matched.
- **Inside ANSYS (MAPDL 2024 R1):** one cube element was pulled to 12 % strain. ANSYS's stress matched the expected answer to **0.000012 MPa** at all 240 steps. The final stress was 75.41 MPa.
- This is **verification** (the code does what the model says). It is not **validation** (proof that the model matches real metal); we have no experiments.

---

## Part 2. Microstructure (porosity) in the FE model: 7 of 10 teams got this

### Q8. How is porosity (the heterogeneous microstructure) included in your FE simulation?

**In short:** as an **average property**, not as real holes. Each simulation has **one porosity value** for the whole bracket.

- Porosity enters through two inputs of the USERMAT:
  1. **density** (porosity φ = 1 − ρ/2700): this slightly changes the **yield and flow stress**;
  2. **shear modulus G**: this changes the **stiffness**, and, as a model input, also the flow stress. In one study we tied G to porosity: G = 25300 × (1 − φ).
- **Not included:** the actual pores (their size, shape and position), the stress concentrations around them, pores growing or joining, and variation of porosity from place to place.
- **The only real "defect" we modelled** is the crack in the critical-flaw-length study.
- **How it could be improved:** put measured porosity (from CT scans) element by element; model real pores in a small sample (an RVE) and learn from it; or use a porous-metal model such as **Gurson**.

### Q9. How does porosity affect the stress in our data?

**In short:** a little. Going from 0 % to 7.85 % porosity lowers the stress by only **0.34 %** (about 0.3 MPa).

- We compared 72 pairs of simulations that differ **only** in density. In **all 72**, lower density gave lower stress, so the effect is real and consistent.
- It grows with temperature: 0.25 % at 30 °C, 0.30 % at 100 °C, 0.53 % at 200 °C.
- Our model reproduces it well: it predicts **0.31 %** against the data's 0.34 %.
- For comparison, changing G over its range changes the stress by 5.45 %, about **16 times more**.

### Q10. Why did we assume G = 25300 (1 − φ)? Why is the result called a "lower estimate"?

**In short:** we needed a rule for how stiffness falls with porosity. This simple rule fits the data's G values exactly, but it is the **gentlest possible fall**, so the real effect is probably bigger.

- In a real part, more holes means **less stiffness**. The data did not give that link, so we had to assume one (decision D5).
- The data's three G values are exactly 25300 × (1 − φ) at their three porosities. That is why we chose this rule.
- It is the **upper limit** of stiffness (the "Voigt" rule): no real pore shape is stiffer. Real pores reduce G **faster**.
- So our porosity effect (−3.38 %) is probably on the **small side**: a **lower estimate**. (Strictly, a stiffness bound is not a proven bound on the peak force, so say "lower estimate", not "minimum".)

### Q11. What did porosity do to the bracket?

**In short:** with density alone, almost nothing (**−0.17 %**). With stiffness also falling, a small but clear drop (**−3.38 %** in peak force).

| From φ = 0 to 7.85 % | Change |
|---|---|
| Density only (G fixed) | peak force **−0.17 %** |
| Density + G = 25300(1 − φ) | stiffness **−7.85 %**, peak force **−3.38 %**, force at 2 mm **−5.12 %** |

So **porosity acts on the bracket mainly through stiffness (G)**: per percent change, G acts about **19 times** more strongly than density.

### Q12. The literature says porosity is very harmful. Why is our effect so small?

**In short:** because our model only captures part of what pores do. There is no contradiction.

1. **Our data** changed density alone, and density alone changes the stress very little (0.34 %).
2. **Stiffness:** once G also falls with porosity, the effect is 20 times bigger (−3.38 %), and even that is a lower estimate.
3. **No real pores:** our material model has no holes, so no stress concentration (a round pore roughly doubles the local stress) and no growth of pores.
4. **What the literature measures:** pores mostly reduce **ductility** (how far it stretches before breaking) and **fatigue life** (repeated loading). We calculated a **peak force under one steady pull**, which is the least sensitive quantity.
5. **Fracture:** no published toughness-against-porosity relation was found, so porosity entered our crack check only through the stiffness and the collapse load.

---

## Part 3. Mesh: 6 of 10 teams got this (often as the 9-mark question)

### Q13. Which mesh and element type did you use, and why?

**In short:** about **7,300 brick-shaped, curved-edge elements (SOLID186)**, about 5 mm in size, arranged in 8 layers through the 40 mm thickness.

- **7,304 SOLID186 elements:** 7,240 bricks (hexahedra) and 64 wedges.
- **Quadratic (20-node):** their edges can bend, so they capture the **bending** of the bracket arm and the **curved fillet** well.
- **Bricks rather than tetrahedra:** the bracket is a straight extrusion, so it can be meshed in neat layers. Bricks give better accuracy for the same number of elements. Simple (linear) tetrahedra are too stiff, especially for plastic flow.
- The **crack model** used 2D PLANE183 elements, with special **"quarter-point" elements** at the crack tip to capture the very sharp stress there.

### Q14. What happened when you made the mesh finer? Why?

**In short:** the **stiffness did not change**, but the **peak force dropped by 9.8 %**. That is because our material **softens**.

| 5 mm → 2.5 mm | Our model (softening) | Hardening material (EP) |
|---|---|---|
| Stiffness | −0.11 % (no real change) | −0.11 % |
| Peak force | **−9.8 %** (100.5 → 90.6 kN) | −0.69 % |
| Later forces | up to −19.2 % | < 1 % |
| Largest plastic strain | 0.12 → 0.32 | ×1.51 |

**Why:** in a **softening** material, once one small zone starts to yield it gets weaker, so all the further stretching goes into that zone (**localisation**). With nothing in the model to set its width, the zone tends to be about **one element wide**, so a finer mesh gives a thinner, weaker zone and a lower force. A **hardening** material spreads the stretching out instead, so it barely notices the mesh.

**Meaning:** forces **after yielding**, including the peak, are **not a reliable strength**. They depend on the mesh.

### Q15. How does mesh size affect the sensitivity to porosity and strain rate?

**In short:** the **stiffness part** of the porosity effect is safe from the mesh, but the **after-yield part** may change with the mesh. We did not test rate on the bracket at all.

- **Porosity:** the porosity runs were done on the 5 mm mesh only.
  - The stiffness drop (−7.85 %) is reliable, because stiffness does not depend on the mesh.
  - The peak and after-peak changes (−3.38 %, −5.12 %) are comparisons on the same mesh, so some mesh error cancels. But the finer mesh peaks earlier (at 0.845 mm instead of 1.150 mm), so these numbers could change. **Not tested**; it is a limitation.
- **Strain rate:** in the bracket runs the rate is a **fixed number** (10⁻⁴ s⁻¹), not something ANSYS calculates. So the mesh cannot change it in our runs. (A truly rate-dependent model would partly *reduce* the mesh problem.)
- **Mesh type:** a different mesh of the same size (Workbench's own, 6,696 elements) gave the same stiffness and a peak 2.3 % higher. So the mesh **type** also matters after yield.

### Q16. What are "localisation" and "regularisation"?

**In short:** *localisation* is all the deformation crowding into a thin band. *Regularisation* is giving the model a built-in **length**, so the band has a real width and the answer stops depending on the mesh.

- Without regularisation, the band is as thin as one element. Refining the mesh changes the answer forever and never settles.
- Ways to regularise: scale the softening with element size (crack-band method); make the stress depend on neighbouring points (nonlocal or gradient models); or add a little rate dependence.
- Our model has **no regularisation**. That is listed as future work.

---

## Part 4. The material equation: 5 of 10 teams got this

### Q17. Write and explain the Johnson–Cook model.

**In short:** it gives the yield stress as **three simple factors multiplied together**: one for strain, one for strain rate, and one for temperature.

**σ = (A + B·εⁿ) × (1 + C·ln ε̇\*) × (1 − T\*ᵐ)**

- **A + B·εⁿ:** strain hardening. A is the yield stress; B and n say how fast it hardens.
- **1 + C·ln ε̇\*:** faster loading makes the metal stronger. ε̇\* = rate ÷ reference rate.
- **1 − T\*ᵐ:** heat makes it weaker. T\* = (T − room T) ÷ (melting T − room T), which is 0 at room temperature and 1 at melting.
- It is popular because it is simple, has few constants, and is built into FE programs.

### Q18. How is your Equation 1 different?

**In short:** we changed one sign and added two factors.

**σ_JC = [A − B·εⁿ] × [1 + C·ln ε̇\*] × [1 − T\*ᵐ] × [G/G₀]^q × [1 − φ]^r**

1. **Minus instead of plus:** all 73 of our curves **soften** (stress falls as strain grows).
2. **[G/G₀]^q:** the shear modulus effect.
3. **[1 − φ]^r:** the porosity effect.
- Fixed values: reference rate 10⁻⁵ s⁻¹; T\* = (T − 30)/(600 − 30), using 30 °C as the reference and 600 °C as the melting temperature; G₀ = 25300 MPa; φ = 1 − ρ/2700.
- Fitted values: A 148.77, B 526.23, n 0.828, C 0.0292, m 1.113, q 0.717, **r = 0**.
- **Safety limits:** B is written so that A − B·εⁿ can never go negative; C, q and r cannot be negative (otherwise the fit said porosity *raises* stress, r = −0.027).

### Q19. Why is Equation 1 alone not good enough?

**In short:** it gives **every condition the same curve shape**, but our data's shape changes with temperature and rate.

- Temperature, rate, G and porosity only **multiply** the curve, which moves it up or down. They cannot bend it differently.
- With our constants, the stress at 10 % strain is always **0.476** of the starting stress. In the data it ranges from **0.71** (cold and slow) to **0.06** (case 60, hot and slow).
- So Equation 1 alone has an error of **7.37 MPa** on the test set (about 7 % of the stress).

### Q20. What is the JC-PINN (σ = σ_JC × exp(δ))?

**In short:** Equation 1 multiplied by a **correction factor** from a small neural network.

- **σ_JC** = Equation 1 (the physics part).
- **δ** = a small neural network (5 inputs → 16 → 16 → 1, 385 numbers inside).
- **exp(δ)** = the correction factor. exp(δ) = 0.9 means "10 % below Equation 1". It can never make the stress negative.
- The network **starts at zero** (δ = 0, so the factor is 1). Before training, the model **is** Equation 1, and training only adds what the equation misses.
- **Five copies** were trained and averaged, which makes the result more stable.

### Q21. Why use a Johnson–Cook-type equation for the ML model, and not a simple polynomial?

**In short:** Johnson–Cook has **meaning**; a polynomial is just curve fitting.

- **Johnson–Cook:** every constant means something (strength, rate effect, heat effect, porosity effect). The trends have the right direction, it needs only 7 constants, and it gives the network a sensible starting point.
- **Polynomial:** the numbers mean nothing physically. Inputs of very different size (rate 0.00001–0.001, density ≈ 2700) give huge, unstable coefficients, and outside the data it can shoot off and even give negative stress.
- **Honest note:** Equation 1 alone was too rigid, so we added the network. A network without Equation 1 (the "control", Q23) was slightly more accurate. So Johnson–Cook gave us **understanding**, not extra accuracy.

### Q22. Why a PINN-style model and not another ML model?

**In short:** we wanted a model with **real physics inside** that also works at **conditions it has not seen**.

- A **plain neural network** (MLP) was very accurate on the test set (0.143 MPa) but poor at unseen conditions (11.90 MPa).
- **Equation 1 alone** was too rigid (7.37 MPa).
- Our **hybrid** keeps the equation's meaning and lets the network fix its shape: 0.439 MPa on the test set and **6.23 MPa at unseen conditions**, about half the MLP's error.
- **Honest note:** the "physics penalty" part of the PINN was tested but did not help, so its weight was set to **0** (λ = 0).

### Q23. What is the "control" model, and what did it show?

**In short:** the same network **without Equation 1**. It was slightly better, which shows Equation 1 adds understanding, not accuracy.

- It was built **exactly** like the JC-PINN, except Equation 1 was replaced by a constant.
- **Test error:** control 0.338 against JC-PINN 0.439 MPa. **Unseen conditions:** 5.63 against 6.23.
- **Why:** Equation 1 forces one curve shape, and the network wastes effort undoing it.
- **Why we still kept the JC-PINN:** the project's question was whether Equation 1 can govern the model; the JC-PINN has named constants and correct trends; and swapping models after seeing test results would be cheating the test.

---

## Part 5. Ranking the inputs: 4 of 10 teams got this

### Q24. Rank strain, temperature, strain rate, shear modulus and porosity by their effect on plastic deformation.

**In short:** **strain ≈ temperature > strain rate > shear modulus > porosity.**

Figures for temperature and rate are from our model at the study point (φ = 4 %, G = 24541 MPa); the data give the same picture.

| Input | How much it changes the stress | Rank |
|---|---|---|
| **Strain** | Stress falls about **50 %** from 0 to 10 % strain on average over the data (138 → 68 MPa); at the study point 136 → 75 MPa (−45 %) | 1 |
| **Temperature** | 30 → 200 °C (at 10⁻⁴ s⁻¹): −14 % at the start of the curve but **−73 %** at 10 % strain | 1–2 |
| **Strain rate** | 100× faster (at 100 °C): **+25 %** at the start but **−16 %** at the end (the curves cross; the data show −18 to −21 % at the end) | 3 |
| **Shear modulus G** | 25300 → 23314 MPa (its full range): **−5.45 %** | 4 |
| **Porosity (density)** | 0 → 7.85 %: **−0.34 %** | 5 |

**Why:** heat and strain drive the softening. Rate matters moderately at these slow rates. G sets the general stress level. Density alone barely matters *in these simulations*. In a **real** part, porosity also lowers G and creates cracks, so it matters more than rank 5 suggests.

---

## Part 6. Explaining our results: the usual 9-mark questions

### Q25. Explain the bracket's force–displacement curve.

**In short:** we pushed the bore up by 2 mm and measured the force. The force rose to a **peak of 100.5 kN** and then **fell to 86.3 kN**, because our material softens.

- **x-axis:** how far the bore was pushed (0 to 2 mm). **y-axis:** the reaction force at the mounting (kN).
- **Elastic material:** a straight line (281.5 kN at 2 mm), because it never yields.
- **Elastic–plastic (EP) card:** yields, then keeps getting stronger (220.5 kN at 2 mm).
- **Our JC-PINN:** a lower slope (it is less stiff, see Q31), a **peak at 1.15 mm**, then a fall.
- **Checks:** the stiffness ratio 120.0/140.8 = 0.852 equals the ratio of the two Young's moduli; and the highest stress in the bracket, 136.0 MPa, equals our model's starting yield stress.
- **We used a pushed displacement, not a force,** so that ANSYS could follow the force *down* after the peak.

### Q26. Is the falling force (softening) reasonable?

**In short:** numerically yes, but physically only as far as the data are. The **peak is not a real strength**.

- It is **consistent:** all 73 input curves soften, so the bracket softens too.
- **Why the data soften is unknown;** the simulation generator was not documented. It could be heating, damage, or how the stress was recorded. Those are guesses.
- **The peak and the fall depend on the mesh** (−9.8 % with smaller elements). So 100.5 kN is **not** a breaking load or a design value.

### Q27. Explain the test results.

**In short:** on 37 unseen simulations the model's typical error was **0.439 MPa**, about **0.4 % of the stress**.

- The model was **locked** before the test data were opened, then tested **once**.
- **R² = 0.99952:** the predictions explain 99.95 % of the variation.
- **94.9 %** of all test points are within **±1 MPa**.
- The worst curve error is 0.841 MPa (case 10). The average bias is +0.009 MPa (no tendency to over- or under-predict).
- It is **17 times better** than Equation 1 alone (7.37 MPa).
- The training error (0.356) is close to the test error (0.439), so it **did not over-fit**.

### Q28. What is RMSE?

**In short:** RMSE (root-mean-square error) is the **typical size of the error**, in MPa.

- For each curve: take the error at each of the 120 points, **square** them, take the **average**, then the **square root**.
- **Squaring** stops plus and minus errors cancelling, and gives big errors more weight.
- The **square root** brings the answer back to MPa.
- Our reported number is the **average of the 37 curves' RMSEs** = 0.439 MPa, so each simulation counts equally.

### Q29. Where is the model weakest, and why?

**In short:** at **30 °C and 10⁻⁴ s⁻¹** (0.80 MPa), because that condition had **only one training simulation**.

- The random split happened to put 8 of its 9 simulations in the test set and only 1 in training.
- **The 8 worst test curves are all from this condition.**
- Its error is still below 1 MPa.

### Q30. Why is the plain MLP better on the test but worse at unseen conditions?

**In short:** the test set **resembles the training data closely**, and the MLP is great at filling in between similar curves. When a whole condition is hidden, it has nothing close to copy.

- **Random test split:** almost every test curve has a near-twin in training (same temperature and rate). MLP 0.143 against JC-PINN 0.439.
- **Hide a whole temperature/rate group:** MLP 11.90 against JC-PINN **6.23**.
- Our model was deliberately made **smoother** (strong regularisation), which costs a little precision but helps at new conditions.

---

## Part 7. Checking our inputs and choices

### Q31. The EP card has a yield stress of 251 MPa. Is that compatible with your ML model? What is the effect?

**In short:** **no.** Our model starts yielding at **136 MPa** and softens; the EP card starts at **251 MPa** and hardens. They describe **different materials**.

- Our model at the study point (100 °C, 10⁻⁴ s⁻¹, φ = 4 %): 136.06 MPa, falling to 75.41 MPa.
- The EP card: 251 MPa, rising to 524 MPa, with no recorded source. Its stiffness (E = 76,600 MPa) is also higher than ours (65,279 MPa).
- **Effect on the bracket:** the EP run is stiffer (140.8 against 120.0 kN/mm), stronger (220.5 kN at 2 mm against a 100.5 kN peak), and its largest plastic strain ends up somewhere else: at the fillet for EP, at the loaded bore for ours. (Ours first yields at the fillet, at UY = 0.55 mm. The elastic stress is highest there, so the EP card should also yield there first, but that was not recorded separately.)
- So the EP run is only a **reference**. It does not validate our model.

### Q32. The elastic run shows 690 MPa. Is that reasonable?

**In short:** **no**, not physically. A purely elastic material never yields, so its stress just keeps climbing.

- It is still useful **below yield**: it gives the stiffness (140.8 kN/mm) and the stress **per kN** of load (3.788 MPa per kN at the fillet).
- That is how we found that the fillet starts yielding at **136.06 ÷ 3.788 = 35.9 kN**.

### Q33. Is temperature variation included in the FE calculation?

**In short:** **no.** All bracket runs are at a **fixed 100 °C**.

- Temperature is a fixed input of the USERMAT. There is no heat analysis and no thermal expansion.
- The strain rate is also fixed (10⁻⁴ s⁻¹).
- Temperature effects were studied in the **material model** (30–200 °C). A hot bracket would be much weaker (at 10⁻⁴ s⁻¹, about −73 % stress at large strain at 200 °C against 30 °C).

### Q34. Was symmetry used to reduce the model?

**In short:** **no.** We modelled the whole bracket.

- In its main plane, the bracket is **not symmetric** (two different arms, one fillet, the load on one side of the bore).
- Through its 40 mm thickness it **is** symmetric, so a half-thickness model would have worked; we kept the full model from the team's mesh.
- We **did** use the straight-extrusion shape for the crack study: a **2D slice** (plane strain).

### Q35. Why push only the upper half of the bore, and why use a displacement instead of a force?

**In short:** a pin can only **push**, and a displacement lets the solver follow the force **after** the peak.

- The pin load acts **upwards** (+Y) and presses only on the half of the hole it pushes into; the other half lifts away.
- No real service force was known, so we imposed a **displacement** (UY = +2 mm) and read the force.
- With a pushed displacement, ANSYS can trace the falling (softening) part. With a fixed force, it would fail at the peak.

---

## Part 8. Critical flaw length (CL)

### Q36. What is CL, and how did you find it?

**In short:** CL is the **longest crack the bracket can carry without breaking** at a given load. We found that it is **longer than 30 mm**.

1. **Load:** 35.9 kN, the load at which the fillet first yields (Q38).
2. **Crack:** a crack at the R10 fillet (the hot spot), modelled in a 2D slice, lengths 1 to 30 mm.
3. **Crack driving force (K_I):** how hard the load pulls the crack open (Q39).
4. **Collapse load:** the most the cracked part can carry before the metal gives way (Q40).
5. **Failure check:** the BS 7910 **failure assessment diagram** (FAD, Q41).
6. **Result:** no crack up to 30 mm fails, at any porosity, so **CL > 30 mm**.

### Q37. What is K_mat, and how was it chosen?

**In short:** K_mat is the material's **fracture toughness**: how much crack-tip loading it can survive. We **did not measure it**; we took values from published tests.

- If the crack's K_I reaches K_mat, the crack runs and the part breaks.
- It is normally measured on a cracked test block (standard ASTM E399).
- Published values for printed AlSi10Mg: 40–60 (Hitzler), 35.9/40.5/49.8 (AlRedha), about 20–30 (Paul).
- We used **36, 40 and 50 MPa√m**, the same at every porosity, because no published toughness-against-porosity relation was found.
- If toughness were as low as 20, CL would drop to about **23.4–23.5 mm**.

### Q38. Why 35.9 kN?

**In short:** it is the load at which the bracket **first starts to yield** at its most highly stressed spot, the R10 fillet. No real service load was known.

- **35.9 kN = 136.06 MPa ÷ 3.788 MPa per kN.** (The other possible limit, 100.5 ÷ (1.5 × 1.15) = 58.3 kN, is higher, so 35.9 kN controls.)
- Aircraft rules (damage tolerance) say a **cracked** part must still carry the **limit load**, with no extra ×1.5 safety factor. So we checked CL at 35.9 kN.
- We also checked 41.3 kN (35.9 × 1.15 fitting factor): still safe.
- On the finer mesh the same estimate gives about 28.5 kN (where that highest stress sits was not recorded). A lower load only makes CL longer.

### Q39. What is crack driving force (K_I)? What is k(a)?

**In short:** K_I measures **how hard the load pulls the crack tip open**. k(a) is K_I per kN of load, for a crack of length a.

- Simple formula (Background): **K_I = Y·σ·√(πa)**, which rises with stress and crack length.
- Our bracket's shape is too complex for that formula, so we **calculated K_I with FE**.
- k(a) rises from **0.199** (1 mm crack) to **0.577** (30 mm crack) MPa√m per kN.
- Example: 30 mm crack at 35.9 kN → K_I = 0.577 × 35.9 = **20.7 MPa√m**, well below 36.

### Q40. What is the collapse load?

**In short:** the **largest load the cracked bracket can carry** before the metal around the crack gives way, even if the crack itself does not run.

- We found it by running our USERMAT on each cracked shape and taking the **peak force**.
- It stays around 86–93 kN for cracks up to 20 mm, then drops (about 50 kN at 30 mm, because little metal is left).
- Porosity lowers it slightly (at 30 mm: 52.1 / 51.0 / 50.0 kN at 0 / 4 / 7.85 %).

### Q41. What is the failure assessment diagram (FAD)?

**In short:** a chart that checks **two ways of failing at once**: the crack running (fracture) and the metal giving way (collapse).

- **K_r = K_I ÷ K_mat:** how close the crack is to its toughness limit.
- **L_r = load ÷ collapse load:** how close the metal is to collapse.
- Plot the point (L_r, K_r). **Inside the curve = safe; on the curve = failure.**
- Weakest case (30 mm, 7.85 % porosity, K_mat 36): at 35.9 kN, K_r = 0.58 and L_r = 0.72, while the curve is at 0.85. **Safe.** It fails only at **44.8 kN**.
- The FAD stays valid when the metal yields; a simple K = K_IC check does not.

### Q42. Why did you test several crack lengths?

**In short:** CL is the **answer** we are looking for, so we had to try many lengths and see where the bracket stops coping.

- Each crack length is a different shape, so it needs its own FE run.
- We used 1, 2, 4, 6, 8, 12, 16, 20, 25 and 30 mm (closer together at small lengths).
- For each length we found the **failure load**, then looked for the length where it drops to 35.9 kN.
- It never dropped that low within 30 mm, hence **CL > 30 mm**.

### Q43. What does "CL > 30 mm" really mean?

**In short:** **every crack we tried, up to 30 mm, survived the load.** We know CL is longer than 30 mm, but not its exact value.

- It is a **lower bound**, not a number.
- The bracket is **limited by yielding, not by cracking**: even a 30 mm crack carries 1.25 × the limit load.
- It is a **one-time static check**, not a fatigue (repeated loading) check.

---

## Part 9. How we built and tested the ML model

### Q44. How did you split the data, and why by simulation?

**In short:** **36 simulations for training, 37 for testing**, chosen at random (seed 42). Each whole curve stays on one side.

- Neighbouring points on the same curve are very similar, so splitting **points** would put near-copies in both training and test. The test would look falsely easy.
- Splitting by **whole simulations** keeps the test honest.

### Q45. Why resample every curve to 120 points?

**In short:** so that **every simulation counts equally**.

- Slow runs had 100,000 rows and fast ones only 1,000. Without resampling, the slow runs would dominate training.
- All curves were put on the same 120 strains, from 0.0002 to 0.0999.

### Q46. What is "the lock", and why is it important?

**In short:** we **saved and fingerprinted** the final model **before** opening the test data, so we could not tune it on the test.

- A SHA-256 fingerprint of the model file was saved first. Changing even one number would change the fingerprint.
- The model was then tested **once**.
- **Honest note:** the test cases had been looked at in earlier project stages, so the test is **not fully blind**.

### Q47. Why train five copies (an ensemble)?

**In short:** to average out the randomness of training and get a **more stable** answer.

- The five copies were trained with different random starts and averaged (in log terms).
- The average (0.439) was better than four of the five copies on their own.
- Their typical spread (standard deviation) is about 0.1 MPa.

### Q48. What does λ = 0 mean? What are collocation points?

**In short:** λ is the weight of the **physics penalty**. λ = 0 means that penalty is **switched off** in the final model.

- **Collocation points:** 4,096 extra input points (up to 300 °C) where we asked the model to follow Equation 1. There are no data at these points.
- We tried 14 settings with and without this penalty, using training data only. **No penalty (λ = 0) scored best**, because Equation 1 is about 10 % off and pulling towards it made things worse.

### Q49. Is the model valid above 200 °C?

**In short:** **no.** There are no data above 200 °C, so anything there is an unchecked guess.

- The model still gives a curve at 300 °C, but nothing supports it.
- The USERMAT **flags** it (flag 4).

---

## Part 10. Alternatives, limits and next steps

### Q50. Suggest an alternative ML model or approach for a porosity-sensitive material law.

**In short:** several options would work; choose by what you need.

- **Gaussian process:** smooth and gives error bars; good for small data.
- **A network that predicts the whole curve shape** (PCA coefficients).
- **A recurrent network (RNN/LSTM):** if the loading goes up and down (history matters).
- **Real-pore simulations (from CT) + ML:** includes the actual pore shapes.
- **Gurson porous-plasticity model** with ML-fitted constants.
- **An ensemble or Bayesian network:** gives uncertainty, which matters for safety.

### Q51. What are the main limits of your project?

**In short:** the model matches **simulations**, not real experiments, and some results depend on assumptions.

- The test was not fully blind.
- The data are simulations; **nothing is validated by experiment**.
- The units were confirmed by the user, but the data generator was not documented.
- Nothing is validated above 200 °C.
- Porosity's stiffness effect is **assumed** (G = 25300(1 − φ)).
- Results **after yielding depend on the mesh**.
- CL is a **bound** (> 30 mm), from a 2D model, at a capability-based load (not a service load), with literature toughness.

### Q52. What would you do next?

**In short:** replace assumptions with measurements and fix the mesh problem.

1. Measure how stiffness falls with porosity (G against φ).
2. Add a length scale to the softening, so results stop depending on the mesh.
3. Get a real service load, measured toughness against porosity, and a 3D crack model, to turn CL > 30 mm into a number.
4. Do a fatigue check (flight loads repeat).
5. Test real printed parts.

---

### Quick numbers to remember

| | |
|---|---|
| Data | 73 simulations (36 train / 37 test); 120 points per curve |
| Test error | **0.439 MPa** (R² 0.99952; 94.9 % within ±1 MPa); 17× better than Equation 1 alone (7.37) |
| Unseen conditions | JC-PINN **6.23**, plain MLP 11.90, control 5.63 MPa |
| USERMAT check | 2 × 10⁻¹⁵ offline; **1.2 × 10⁻⁵ MPa** in ANSYS |
| Bracket | peak **100.5 kN** at 1.15 mm, then 86.3 kN at 2 mm |
| Porosity on the bracket | density only **−0.17 %**; with G coupled **−3.38 %** |
| Mesh 5 → 2.5 mm | stiffness −0.11 %, peak **−9.8 %** |
| CL | **> 30 mm** at 35.9 kN (toughness 36–50 MPa√m); weakest case fails at 44.8 kN |
