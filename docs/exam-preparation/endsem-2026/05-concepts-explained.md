# The four core ideas of our project, explained from the beginning

**For:** Team 8 (Pranav, Dinesh, Saravanan, Amit), ME5127 end-semester examination, 3 December 2026.\
**What this is:** a plain explanation of **porosity**, the **JC-PINN**, the **USERMAT** and the **critical flaw length (CL)**. For each one it covers what it is, how it works, what it is used for, where it appears in our project, and every term you need. Every term is defined the first time it appears, and each part ends with a table of its terms.

**Sources.** Project numbers come from `report/numbers.json`, the saved result files and our submitted report ("report p. N"). General textbook material is marked **Background**. Nothing here changes the model; it only explains it.

---

## 0. The big picture: how the four ideas fit together

Our project asks one question: *how does porosity affect a 3D-printed aluminium aircraft bracket, and how long a crack can that bracket carry?* The four ideas form a chain:

```
 POROSITY                 JC-PINN                    USERMAT                     CRITICAL FLAW LENGTH
 the problem              the material model         the bridge into ANSYS       the final answer
 pores in printed   ──►   predicts how strong the ──► puts that model inside ──► how long a crack at the
 AlSi10Mg lower           porous metal is at any     every point of the          R10 fillet can be before
 density and              temperature, strain rate,  bracket's finite-element    the bracket fails at its
 stiffness                porosity and strain        model in ANSYS              limit load
```

In one sentence each:

- **Porosity** is the fraction of the metal's volume that is empty holes (pores). Printing leaves pores, and pores can weaken the part.
- The **JC-PINN** is our material model: a modified Johnson–Cook equation multiplied by a small neural-network correction. It predicts the stress in the porous alloy.
- The **USERMAT** is a Fortran subroutine that lets ANSYS use the JC-PINN as the material of the bracket.
- The **critical flaw length (CL)** is the longest crack the bracket can carry at a given load without failing. We found CL > 30 mm at the bracket's 35.9 kN limit load.

---

# Part 1. Porosity

## 1.1 What porosity is

**Porosity** (symbol **φ**, the Greek letter "phi") is the fraction of a material's volume that is empty space:

> φ = (volume of pores) ÷ (total volume)

A **pore** is a small hole or void inside the solid. φ = 0 means a fully dense, solid metal; φ = 0.04 (4 %) means 4 % of the volume is empty.

**Density** (symbol **ρ**, "rho") is mass per unit volume, in kg/m³. Pores contain no metal, so a porous part is lighter for its size than a solid one. If the solid metal has density ρ₀, the porous metal has density ρ = ρ₀(1 − φ). Rearranging gives the formula we use:

> **φ = 1 − ρ/ρ₀**, with ρ₀ = 2700 kg/m³ for fully dense AlSi10Mg

The quantity ρ/ρ₀ = 1 − φ is called the **relative density** or **solid fraction**.

## 1.2 Where the pores come from: LPBF and AlSi10Mg

**Additive manufacturing (AM)** means building a part layer by layer instead of cutting it from a block. It is also called 3D printing.

**Laser powder bed fusion (LPBF)** is the AM process our bracket is designed for. A thin layer of metal powder is spread on a plate. A laser melts the regions that belong to the part. The plate drops by one layer, new powder is spread, and the laser melts the next layer. The molten metal cools in microseconds, so the alloy gets a very fine structure.

**AlSi10Mg** is an aluminium alloy with about 10 % silicon (Si) and a little magnesium (Mg). Aluminium gives low weight and ductility (the ability to deform without breaking). Silicon makes the alloy flow and solidify well, so it prints and casts well. Magnesium allows strengthening by heat treatment. **Background:** this is typical alloy information; we have no measured composition or microscopy for our material.

LPBF can leave three kinds of pore (report p. 3; **Background** for the descriptions):

| Pore type | How it forms | Shape |
|---|---|---|
| **Gas pore** | gas trapped in the powder or the melt cannot escape before the metal freezes | small, round |
| **Keyhole pore** | too much laser energy boils the metal and makes a deep vapour hole ("keyhole") that collapses and traps gas | round to irregular |
| **Lack-of-fusion void** | too little energy, so neighbouring tracks or layers do not fuse fully; unmelted powder may remain | irregular, flat, often between layers |

## 1.3 Why porosity matters for an aircraft part

Pores matter for four reasons (report p. 3; **Background**):

1. **Less metal carries the load.** A section with pores has less solid area, so the stress in the remaining metal is higher.
2. **Stiffness falls faster than density.** Stress has to flow around each pore. This makes the porous solid more flexible than the simple loss of metal suggests. **Stiffness** is the resistance to elastic deformation; it is measured by **Young's modulus E** (stress ÷ strain in tension) and the **shear modulus G** (stress ÷ strain in shear). For an isotropic material, E = 2G(1 + ν), where **ν** (Poisson's ratio) is the sideways contraction ratio, about 0.33 for aluminium.
3. **Stress concentrates at pores.** The stress at the edge of a hole is higher than the average stress. **Background:** for a spherical hole the local stress is about twice the average; a sharp, flat lack-of-fusion void raises it far more. Yielding and cracks start there.
4. **A pore acts like a ready-made crack.** Under repeated flight loads (**fatigue**), cracks grow from the largest pores. This is why porosity links directly to the critical flaw length (Part 4).

## 1.4 How porosity appears in our data

Our instructor supplied 73 simulated stress–strain curves (Part 2). There is **no porosity column** in the data. Each simulation has a **density** instead, and we were told that density stands for porosity (decision D2, user-confirmed on 17 November 2026). So φ = 1 − ρ/2700:

| Density ρ (kg/m³) | Porosity φ | Where it appears |
|---|---|---|
| 2700 | 0 % | in the data (fully dense) |
| 2619 | 3 % | in the data |
| **2592** | **4 %** | **our study point**: not in the data, chosen as the study condition |
| 2488.05 | 7.85 % | in the data |

**Worked example.** At ρ = 2592 kg/m³: φ = 1 − 2592/2700 = 1 − 0.96 = **0.04 = 4 %**.

The data also contain three levels of shear modulus: G = 25300, 24541 and 23313.95 MPa. In the simulations, **density and G were varied independently**: every density appears with every G.

## 1.5 Porosity and stiffness: the G(φ) relation

In a real printed part, G falls as porosity rises. The data do not say *how fast*, so we needed an assumption. **Background:** two simple relations:

- **Voigt rule (uniform strain):** G = G₀(1 − φ). For empty pores this is the **upper bound**: no pore shape can give a stiffer solid.
- **Mackenzie (dilute spherical pores, 1950):** G = G₀(1 − 1.88φ) at ν = 0.33. Stiffness falls almost twice as fast.

**Decision D5** (user, 17 November 2026) adopted the Voigt rule:

> **G(φ) = 25300 (1 − φ) MPa**

Why: the data's three G levels follow it exactly (25300 × 0.97 = 24541; 25300 × 0.9215 = 23313.95), and it keeps G inside the data range. Because it is the stiffest possible G(φ), the porosity effects we compute with it are a **lower estimate**: the real effect is probably larger.

**Worked example.** At φ = 4 %: Voigt G = 25300 × 0.96 = **24,288 MPa**. Mackenzie G = 25300 × (1 − 1.8785 × 0.04) = **23,399 MPa**. At 7.85 % Mackenzie gives 21,569 MPa, below the lowest G in the data, so the model would have to extrapolate.

## 1.6 What our data show about porosity

We compared every pair of simulations that differ **only** in density (same temperature, strain rate and G) (report p. 19; numbers.json):

- In **all 72 of 72 pairs**, the lower-density case has the lower stress. The effect is real and consistent.
- It is **small**: from φ = 0 to 7.85 %, the stress falls by **0.34 %** on average, about **0.30 MPa** (numbers.json: PorData, PorMPa).
- It **grows with temperature**: 0.25 % at 30 °C, 0.30 % at 100 °C, 0.53 % at 200 °C.
- Changing G over its range changes the stress by **5.45 %**, about **16 times** more (numbers.json: PorG, PorRatio).
- Our JC-PINN reproduces the effect: **0.31 %**, the correct direction in all 72 pairs (numbers.json: PorModel).

This looks counter-intuitive. A simple "less metal" estimate would give 7.85 %. The explanation is that the density variable in these simulations captures only part of porosity; the stiffness part is carried by G. **We do not claim that pores are harmless.**

## 1.7 Porosity on the bracket and in the crack check

In the ANSYS bracket model (Part 3), with the JC-PINN at 100 °C and 10⁻⁴ s⁻¹ (numbers.json; report pp. 21–22):

| φ 0 → 7.85 % | Change in the bracket's peak force |
|---|---|
| density only (G fixed at 24541 MPa) | **−0.17 %** |
| density and G coupled by G = 25300(1 − φ) | **−3.38 %** (stiffness −7.85 %; force at 2 mm −5.12 %) |
| for comparison: halving the element size | −9.8 % (Part 3.8) |

In the critical-flaw-length check (Part 4), porosity lowers the limit load by **2.3 %** (36.25 → 35.43 kN) and the residual strength of a 30 mm crack by about **2.0 %**. No published relation between toughness and porosity was found, so none was invented (decision F1).

## 1.8 What we can and cannot claim about porosity

- **Can:** in these simulations, density alone has a small, consistent effect; with the assumed Voigt G(φ), the bracket loses at least about 3.4 % of its peak force over 0–7.85 % porosity.
- **Cannot:** that real pores are harmless; that our model captures pore size, shape or location (it does not, because porosity is **homogenised**: averaged into the material properties, not meshed); anything about fatigue.

## Terms for Part 1

| Term | Meaning |
|---|---|
| Porosity φ | Pore volume ÷ total volume |
| Pore | A small empty hole inside a solid |
| Density ρ | Mass per unit volume (kg/m³) |
| Relative density | ρ/ρ₀ = 1 − φ |
| AM, LPBF | Additive manufacturing; laser powder bed fusion (layer-by-layer laser melting of powder) |
| AlSi10Mg | Aluminium alloy with about 10 % silicon and a little magnesium |
| Gas / keyhole / lack-of-fusion pore | Trapped gas / collapsed vapour cavity from too much energy / unfused region from too little energy |
| Young's modulus E, shear modulus G | Elastic stiffness in tension, in shear (MPa) |
| Poisson's ratio ν | Ratio of sideways contraction to stretch; 0.33 assumed |
| Stress concentration | Local stress above the average, at a hole or corner |
| Voigt rule, upper bound | G = G₀(1 − φ); the stiffest possible porous solid |
| Mackenzie relation | G = G₀(1 − 1.88φ), for dilute spherical pores |
| Decision D5 | Our assumption G(φ) = 25300(1 − φ) MPa |
| Lower estimate | Because D5 is the stiffest case, the real porosity effect is probably larger |
| Homogenised | Averaged into material properties rather than modelled pore by pore |
| Fatigue | Damage and crack growth under repeated loading |

---

# Part 2. The JC-PINN

## 2.1 The problem it solves

To analyse the bracket, ANSYS must know, at every point and every load step, **how much stress the material carries for a given strain**. That relation is called a **constitutive law** (or material law). For our porous alloy it depends on five things:

| Input | Symbol | Unit | Values in the data |
|---|---|---|---|
| Temperature | T | °C | 30, 100, 200 |
| Strain rate | ε̇ | s⁻¹ | 10⁻⁵, 10⁻⁴, 10⁻³ |
| Density (stands for porosity) | ρ | kg/m³ | 2700, 2619, 2488.05 |
| Shear modulus | G | MPa | 25300, 24541, 23313.95 |
| Strain | ε (the data column E11) | – | 0 to about 0.1 |

**Definitions.**

- **Stress σ** is force per unit area (MPa = N/mm²).
- **Strain ε** is the change in length divided by the original length (no unit). The data column **E11** is the axial strain.
- **Strain rate ε̇** is how fast the strain changes (per second). 10⁻⁴ s⁻¹ means 0.01 % strain per second, a slow, quasi-static test.
- **Von Mises stress (Svm)** is a single number that combines all the stress components into one "equivalent" stress. Ductile metals yield when it reaches the yield stress. The data's output column is **Svm**.
- **Flow stress σ_y** is the stress needed to keep a metal deforming plastically at the current strain.

The **JC-PINN** is a function that takes the five inputs and returns the stress. "JC" stands for Johnson–Cook, and "PINN" for physics-informed neural network.

## 2.2 The data it was built from

- The instructor planned **108** simulations (4 temperatures × 3 rates × 9 density/G pairs) and supplied **73**. There are none at 300 °C, and only one (case 60) at 200 °C, 10⁻⁵ s⁻¹.
- Each simulation is one **stress–strain curve**: Svm against E11. We treated each one as the response of a small representative volume of porous metal.
- **Every curve softens:** the stress falls as the strain rises (report p. 14). There is no elastic part at the start. Why the generator produced softening is unknown (open question Q2).
- The fall grows with temperature: the stress at 10 % strain is 0.71 of the starting stress at 30 °C, 10⁻⁵ s⁻¹, but 0.20 at 200 °C, 10⁻⁴ s⁻¹, and 0.06 for case 60 (report p. 14).
- **Preparation.** Every curve was resampled to the same **120 strain points** (E11 = 0.0002 to 0.0999), so that each curve counts equally. The 73 cases were split **by case**, 36 for training and 37 for testing (random, seed 42).

## 2.3 Background: the classic Johnson–Cook law

The **Johnson–Cook (JC) law** (Johnson and Cook, 1983) is one of the most used flow-stress laws. It multiplies three factors:

> σ = (A + Bεⁿ) · (1 + C ln ε̇*) · (1 − T*ᵐ)

| Factor | What it describes | Constants |
|---|---|---|
| (A + Bεⁿ) | **Strain hardening**: stress rises with plastic strain | A = yield stress at reference conditions (MPa); B = hardening modulus (MPa); n = hardening exponent |
| (1 + C ln ε̇*) | **Strain-rate hardening**: faster loading → higher stress | C = rate sensitivity; ε̇* = ε̇/ε̇₀, the rate divided by a reference rate |
| (1 − T*ᵐ) | **Thermal softening**: hotter → weaker | m = thermal exponent; T* = (T − T_r)/(T_m − T_r), the **homologous temperature**: 0 at room temperature, 1 at melting |

It is popular because it has few constants and is built into most finite-element programs. Its weakness is that it is **separable** (a product of separate factors), so temperature and rate can only scale the curve up or down; they cannot change its **shape**.

## 2.4 Our Equation 1: the modified Johnson–Cook law

From the user's notes (decisions M1, M2), our governing law is **Equation 1** (report p. 9):

> **σ_JC = [A − Bεⁿ] · [1 + C ln ε̇*] · [1 − T*ᵐ] · [G/G₀]^q · [1 − φ]^r**

with ε̇* = ε̇/10⁻⁵ s⁻¹, T* = max[(T − 30)/(600 − 30), 0], G₀ = 25300 MPa and φ = 1 − ρ/2700.

**Three changes from the classic law:**

1. **A minus sign**, [A − Bεⁿ], because every supplied curve softens. Its slope, −nBεⁿ⁻¹, is negative.
2. **A shear-modulus factor** [G/G₀]^q: a stiffer matrix gives a higher stress (q ≥ 0).
3. **A porosity factor** [1 − φ]^r: more pores give a lower stress (r ≥ 0).

Also, our ε is the **total** axial strain E11, not the plastic strain of the classic law, because the data have no elastic part to subtract (decision M4).

**Why those reference values?** ε̇₀ = 10⁻⁵ s⁻¹ is the slowest rate in the data, so ln ε̇* ≥ 0. 30 °C is the lowest data temperature, so T* = 0 there. 600 °C is the melting reference from the user's notes (**Background:** the Al–Si eutectic melts at 577 °C).

**Keeping the constants physical.** B is written as B = Aβ/0.1ⁿ with 0 ≤ β ≤ 0.99. This guarantees A − Bεⁿ ≥ 0.01A > 0 for every strain up to 0.1, so the stress never becomes zero or negative. C, q and r are bounded at zero or above, so no trend can have the wrong sign. Without that bound, the fit gave r = −0.027, which would mean pores make the metal *stronger*.

**Fitting it ("calibration").** Bounded nonlinear least squares (minimise the sum of squared errors) from 8 starting points, on the 36 training curves. The result (report p. 14; numbers.json):

| A | B | n | C | m | q | r |
|---:|---:|---:|---:|---:|---:|---:|
| 148.77 MPa | 526.23 MPa | 0.828 | 0.0292 | 1.11 | 0.717 | 0 (at its bound) |

**Worked example** at the study point (100 °C, 10⁻⁴ s⁻¹, ρ = 2592, G = 24541) and ε = 0.05:

| Factor | Calculation | Value |
|---|---|---:|
| strain | 148.77 − 526.23 × 0.05^0.828 | 104.66 MPa |
| rate | 1 + 0.0292 × ln(10) | 1.0673 |
| temperature | 1 − (70/570)^1.113 | 0.9032 |
| modulus | (24541/25300)^0.717 = 0.97^0.717 | 0.9784 |
| porosity | 0.96⁰ | 1 |
| **σ_JC** | product | **98.71 MPa** |

**Why Equation 1 alone is not enough.** Because it is separable, the ratio σ(0.0999)/σ(0.0002) is the same for every condition: **0.476**. The data range from 0.71 to 0.06. So Equation 1 alone has a test error of **7.37 MPa** (numbers.json: TestEq), and it misses case 60 by 39.7 MPa (report p. 13, Figure 5).

## 2.5 Background: what a neural network is

A **neural network** is a flexible mathematical function that learns from examples.

- A **neuron** takes some numbers, multiplies each by a **weight**, adds them up with a **bias**, and passes the result through an **activation function**. We use **tanh** (hyperbolic tangent), which turns any number into a value between −1 and +1 and is smooth.
- **Layers:** neurons are arranged in layers. The input layer receives the inputs, the **hidden layers** do the work, and the output layer gives the answer. A network of fully connected layers is called a **multilayer perceptron (MLP)**.
- **Training** means adjusting the weights and biases so that the network's outputs match known answers. A **loss function** measures the mismatch, and an **optimiser** changes the weights step by step to reduce it, using the **gradient** (the direction in which the loss rises fastest).
- **Over-fitting** is when a network memorises its training data but predicts new data badly. **Regularisation** (for example **weight decay**, which penalises large weights) reduces it.

## 2.6 Background: what a physics-informed neural network (PINN) is

A **PINN** (Raissi, Perdikaris and Karniadakis, 2019) is a neural network trained with physics as well as data. Its loss has two parts:

> Loss = (error against the data) + λ × (how much the network breaks a physical equation)

- **λ** (lambda) is the **physics weight**: how much the physics part counts.
- The physics part is evaluated at **collocation points**: input values where no measurement is needed, only the requirement "obey the equation here".
- Physics can also be built in as a **hard constraint**, through the structure of the model, instead of through the loss.

## 2.7 The JC-PINN: how it is built

**The core idea:** keep Equation 1, and let a small network learn a **correction factor** for what Equation 1 misses:

> **σ̂ = σ_JC · exp(δ)**

- σ̂ ("sigma hat") is the predicted stress.
- δ (delta) is the network's output. exp(δ) is the correction factor: exp(δ) = 1 means "Equation 1 is right here", 0.9 means "10 % lower", 1.2 means "20 % higher".
- The exponential always gives a positive number, so the predicted stress is always positive.

**The network** (report p. 9, Figure 3):

| Item | Value |
|---|---|
| Inputs (5) | T, log₁₀ ε̇, ρ, G, E11 |
| Input scaling | each input is **standardised**: z = (x − mean)/(standard deviation), using the training data, so that big numbers (ρ ≈ 2600) and small ones (E11 ≈ 0.05) are treated alike |
| log₁₀ ε̇ | the rates 10⁻⁵, 10⁻⁴, 10⁻³ become −5, −4, −3: equally spaced |
| Layers | 5 inputs → 16 tanh neurons → 16 tanh neurons → 1 output ("5–16–16–1") |
| Parameters | **385** per network (count below) |
| Start | the **last layer's weights and bias are set to zero**, so δ = 0 and exp(δ) = 1 before training: the untrained model is exactly Equation 1 |

**Counting the 385 parameters.**
- Layer 1: 5 inputs × 16 neurons = 80 weights, plus 16 biases = **96**.
- Layer 2: 16 × 16 = 256 weights, plus 16 biases = **272**.
- Output: 16 weights + 1 bias = **17**.
- Total: 96 + 272 + 17 = **385**.

**The ensemble.** We trained **five** copies (called **members**) from different random starts (seeds 0–4). Each member has its own network and its own seven Equation 1 constants: 5 × (385 + 7) = **1,960** numbers in total. Their predictions are combined by the **geometric mean**:

> σ̂ = exp( (1/5) × Σ_k [ln σ_JC,k + δ_k] )

The geometric mean of two numbers a and b is √(ab). Example: 100 and 144 MPa give √14,400 = 120 MPa (the ordinary average would be 122 MPa). An ensemble makes the result less sensitive to the random start. The five members agree to within **0.104 MPa** on average (numbers.json: SpreadMean).

## 2.8 How it was trained

**The loss:**

> L = mean( ((σ̂ − σ)/s_y)² ) + λ × mean(R²) + (α/N) × Σ W²

| Symbol | Meaning |
|---|---|
| σ̂ − σ | prediction error at each of the N = 4,320 training points (36 curves × 120 points) |
| s_y | 27.376 MPa, the spread of the training stresses, to make the error unit-free |
| R | the physics residual at the collocation points |
| α | weight-decay strength, **α = 1** (keeps the weights small and the model smooth) |
| W | the network's weights |

**Two physics residuals were tested** at **4,096** collocation points. They were spread evenly over 30–300 °C and all the other inputs by a **Sobol sequence** (a quasi-random sequence that fills a space evenly):
- **level:** R = δ, meaning "stay close to Equation 1";
- **trend:** R = ∂δ/∂(T, rate, ρ, G), meaning "change with the conditions the way Equation 1 does".

**Optimisers.** **Adam** (an adaptive gradient method, robust at the start): 1,500 steps at a learning rate of 0.005. Then **L-BFGS** (a quasi-Newton method that uses curvature information and is very precise near the minimum): up to 2,500 iterations. The loss of member 0 fell from 0.171 to 0.0028 (report Figure 7).

## 2.9 How the settings were chosen and how it was tested

**Selection, on training cases only.** 14 settings were tried: no physics, three level weights, three trend weights, each with the Equation 1 constants either **frozen** (fixed) or **joint** (trained with the network). Each setting was scored in two ways:

- **case-wise cross-validation (CV):** the 36 training curves were split into 3 groups; each group was predicted by a model trained on the other two. This tests **interpolation**.
- **group hold-out:** every training case at one temperature/rate pair was hidden, and the model predicted them. This tests prediction at a **condition never seen**.

**Balanced score = ½ × (CV error + group error).** The winner was **λ = 0 (no physics penalty), joint constants**: CV 2.098, groups 6.235, score **4.166** MPa (numbers.json). Every physics weight scored worse, because Equation 1 is about 10 % off and has the wrong shape where data are scarce. So physics enters our final model **by structure** (Equation 1 as the backbone, zero start), not by the loss.

**The lock.** The chosen model was saved as `equation.json`, and its **SHA-256 fingerprint** was written down **before** any test file was read. A SHA-256 fingerprint (hash) is a 64-character code that changes completely if one byte of the file changes. So the lock proves that the tested model is the one chosen in advance.

**Test results** (37 cases, 4,440 points, scored once; report p. 15, Table 1):

| Metric | Value | Meaning |
|---|---:|---|
| Mean curve RMSE | **0.439 MPa** | the typical error per curve (**RMSE**, root-mean-square error: the square root of the mean squared error) |
| Median / worst curve | 0.395 / 0.841 MPa | the middle and the worst case (case 10) |
| R² | 0.99952 | the share of the variation in stress that the model explains (1 is perfect) |
| Points within ±1 MPa | 94.9 % | an engineering measure of closeness |
| Mean signed error | +0.009 MPa | **bias**: almost no tendency to over- or under-predict |
| Improvement over Equation 1 | 17 times | 7.37 → 0.439 MPa |

**Honest comparisons:**
- The **plain MLP** from 2 November (no Equation 1) was more precise on the random test split (0.143 MPa), but on hidden temperature/rate groups it had about twice our error (11.90 against 6.235 MPa).
- A **control** (the same network with Equation 1 switched off) scored better everywhere (test 0.338 MPa). So Equation 1 gives the model **structure and interpretability** (named constants, correct trends, positive stress, a known starting point), not accuracy.
- The test is **not blind**: the 37 cases were explored in earlier project stages, although they were never used to fit or select this model.

## 2.10 What it is used for and where

- **To predict stress–strain curves** at any condition inside the data range (30–200 °C, 10⁻⁵–10⁻³ s⁻¹, φ 0–7.85 %). At the study point (100 °C, 10⁻⁴ s⁻¹, φ = 4 %, G = 24541 MPa), it gives **136.06 MPa** at the first strain and **75.41 MPa** at ε = 0.0999.
- **As the flow stress in the USERMAT** (Part 3), at every integration point of the bracket in ANSYS.
- **To study porosity** (Part 1.6) and to set the first-yield load for the crack check (Part 4).
- **Physical checks:** at 2,579 checked points between 30 and 200 °C, the stress always fell with strain and temperature and rose with G and density (report p. 19).
- **Not valid above 200 °C:** curves at 300 °C are unvalidated extrapolation (no data, and λ = 0 means no physics penalty there).

## Terms for Part 2

| Term | Meaning |
|---|---|
| Constitutive law | The relation between stress and strain (and other conditions) for a material |
| Stress σ, strain ε, strain rate ε̇ | Force per area (MPa); relative change in length; strain per second (s⁻¹) |
| Von Mises stress (Svm) | One equivalent stress combining all components; used for yielding |
| Flow stress σ_y | Stress needed to keep deforming plastically |
| Softening / hardening | Flow stress falling / rising with strain |
| Johnson–Cook (JC) law | σ = (A + Bεⁿ)(1 + C ln ε̇*)(1 − T*ᵐ) |
| Homologous temperature T* | (T − T_r)/(T_m − T_r): 0 at the reference, 1 at melting |
| Separable | A product of separate factors; it cannot change the curve's shape |
| Equation 1 | Our modified JC law with a minus sign, a G factor and a porosity factor |
| Calibration | Fitting the constants to data (bounded least squares) |
| Neural network, neuron, weight, bias | A learned function; its unit; the multiplier; the offset |
| tanh | A smooth activation function with outputs between −1 and +1 |
| MLP | Multilayer perceptron, a network of fully connected layers |
| PINN | Physics-informed neural network: loss = data error + λ × physics error |
| λ (lambda) | Physics weight; ours is 0 |
| Collocation points | Inputs where only the physics is checked (4,096 Sobol points) |
| δ, exp(δ) | The network's output; the correction factor applied to Equation 1 |
| Standardisation | z = (x − mean)/standard deviation |
| Ensemble, member, geometric mean | Several trained copies; one copy; the average in log space |
| Loss, optimiser, Adam, L-BFGS | Error to minimise; the algorithm that minimises it; two such algorithms |
| Weight decay α | Penalty on large weights; α = 1 |
| Cross-validation, group hold-out | Testing on hidden cases; testing on a hidden temperature/rate condition |
| Balanced score | ½(CV + group error); the selection rule |
| Lock, SHA-256 | Fingerprint of the model saved before testing |
| RMSE, R², bias | Typical error; share of variation explained; average signed error |
| Control | The same network without Equation 1, run after the lock for comparison |
| Extrapolation | Predicting outside the data range |

---

# Part 3. The USERMAT

## 3.1 Background first: how a finite-element program works

The **finite-element method (FEM)**, or **finite-element analysis (FEA)**, finds how a part deforms and where it is stressed under load.

1. **Mesh.** The part is divided into many small pieces called **elements** (bricks, wedges, tetrahedra). The corners and mid-edges of the elements are **nodes**. Our bracket mesh has **7,304 SOLID186 elements** (20-node quadratic bricks, about 5 mm in size) (numbers.json: MeshElemCoarse).
2. **Unknowns.** The unknowns are the **displacements** of the nodes (how far each node moves in x, y and z). These are the **degrees of freedom (DOF)**.
3. **Inside each element**, the displacement is interpolated from the nodes by **shape functions**. The strain follows from the displacement.
4. **Integration points** (also called Gauss points) are a few special points inside each element where the program evaluates the material law, that is, where it turns strain into stress. All the element's forces are summed from these points.
5. **Equilibrium.** The program looks for displacements at which the internal forces from the stresses balance the external loads. In equation form: ∇·σ + b = 0 (the divergence of the stress plus the body force is zero).
6. **Newton–Raphson iteration.** For a nonlinear material the program cannot solve this in one go. It guesses the displacements, computes the **residual** (the force that is still out of balance), corrects the guess using a **tangent stiffness matrix**, and repeats until the residual is tiny (**convergence**).
7. **Load steps (substeps).** The load is applied in small increments, because plasticity depends on the history.
8. **Reaction force.** At the supports, the program reports the force needed to hold the part. We plot it against the imposed displacement.

**ANSYS** is the finite-element software we used. **ANSYS Mechanical APDL (MAPDL)** is its command-driven solver (we used release **2024 R1**); **ANSYS Workbench** is its graphical environment.

## 3.2 Background: plasticity in a few ideas

- **Elastic deformation** disappears when the load is removed (stress = E × strain). **Plastic deformation** stays.
- **Yield:** plastic flow starts when the von Mises stress reaches the **flow stress** σ_y. This rule is **J2 (von Mises) plasticity**. It ignores the **hydrostatic** (pressure) part of the stress and uses only the **deviatoric** (shape-changing) part, s.
- **Flow rule:** the plastic strain grows in the direction of the deviatoric stress. In J2 plasticity the volume does not change during plastic flow.
- **Equivalent plastic strain (EQPS, ε̄_p or p):** a single number that measures how much plastic strain has accumulated.
- **Hardening modulus H = dσ_y/dε̄_p:** the slope of the flow curve. H > 0 is **hardening**, H = 0 **perfect plasticity**, and **H < 0 softening (our material)**.
- **Tangent modulus Et:** the slope of the stress against total strain after yield, Et = EH/(E + H). Ours is negative: about −584 MPa at ε̄_p = 0.05 at the study point (sensitivity_study_point.json).

## 3.3 What a USERMAT is

ANSYS has many built-in materials (elastic, bilinear and multilinear plasticity, the classic Johnson–Cook law, and so on). None of them is our JC-PINN. ANSYS therefore lets users add their own material through **User Programmable Features (UPF)**. The main one is the **user material subroutine, USERMAT**.

> A **USERMAT** is a Fortran subroutine that you write, compile into a library and link to ANSYS. ANSYS calls it at **every integration point**, in **every equilibrium iteration** of **every substep**, to ask: "given the stress and history at the start of this step, and this strain increment, what is the new stress?"

**USERMAT and UMAT.** **UMAT** is the name of the same kind of subroutine in **Abaqus**, a different FE program. Last year's exam used the word "UMAT" because other teams used Abaqus. We used **ANSYS only** (decisions D4, C1), so ours is a **USERMAT**. If the examiner says "UMAT", answer about our USERMAT and add that UMAT is the Abaqus equivalent.

**Fortran** is a programming language widely used in engineering software. ANSYS user routines are written in it.

## 3.4 What ANSYS gives the USERMAT, and what it must return

| Direction | Item | Meaning |
|---|---|---|
| ANSYS → USERMAT | `stress` | the stress at the start of the increment (6 components: 11, 22, 33, 12, 23, 13) |
| | `dStrain` | the **strain increment** for this step |
| | `ustatev` | the **state variables**: numbers that remember the history at this point (for us, the plastic strain) |
| | `prop` | the **material constants** from the input file (TB,USER) |
| | `Temp`, `dTemp` | the temperature and its change |
| USERMAT → ANSYS | `stress` | the **updated stress** at the end of the increment |
| | `dsdePl` | the **material Jacobian** (consistent tangent): how the new stress changes with the strain increment |
| | `ustatev` | the updated state variables |
| | `epsPl`, `epseq` | the plastic strain and the equivalent plastic strain |
| | `sedEl`, `sedPl` | the elastic and plastic strain-energy densities |
| | `keycut` | a flag: 1 asks ANSYS to cut the step size and try again |

## 3.5 How our USERMAT works, step by step

Our file `umat/jc_pinn_usermat3d.F` has a thin ANSYS wrapper (`usermat3d`) and three core routines:

| Routine | Job |
|---|---|
| `JCPRM` | the stress update (the return mapping, below) and the tangent |
| `JCPFLW` | the flow stress and its slope, holding the strain inside the data range and setting the range flags |
| `JCPSIG` | the JC-PINN itself: Equation 1 and the five networks, and the slope by the chain rule |

**One call, step by step (the return-mapping algorithm):**

1. **Elastic predictor (the "trial" state).** Assume the whole strain increment is elastic: σ_trial = σ_old + C_e : Δε, where C_e is the elastic stiffness built from G and ν. Work out the trial von Mises stress, q_trial.
2. **Yield check.** Ask the JC-PINN for the flow stress σ_y at the current EQPS. If q_trial ≤ σ_y, the step is elastic: accept the trial stress and return the elastic stiffness.
3. **Plastic corrector.** Otherwise the stress is outside the yield surface and must be brought back. In J2 plasticity the correction runs straight back towards the centre in deviatoric stress space. This is called **radial return**. The new von Mises stress is q_new = q_trial − 3G·Δp, where **Δp** is the increase in EQPS.
4. **Consistency.** The new state must lie exactly on the yield surface: q_new = σ_y(p_old + Δp). This gives **one equation for one unknown**:

   > **g(Δp) = q_trial − 3G·Δp − σ_y(p_old + Δp) = 0**

5. **Solve it by Newton's method:** Δp ← Δp + g/(3G + H). The code keeps Δp inside a safe range [0, q_trial/3G] and switches to bisection (halving the range) if a Newton step would leave it. This is a **safeguarded Newton** method. If it fails after 50 iterations, it sets **keycut = 1** and ANSYS halves the substep.
6. **Update.** Scale the trial deviatoric stress by σ_y/q_trial, keep the hydrostatic part, and add Δp to the EQPS.
7. **Return the consistent tangent** (Section 3.6) and the state variables.

**Worked example (illustrative numbers, not a project result).** G = 24541 MPa (so 3G = 73,623 MPa), a constant slope H = −600 MPa, σ_y = 120 MPa and q_trial = 150 MPa. Then Δp = (150 − 120)/(73,623 − 600) = **4.108 × 10⁻⁴**, and q_new = 150 − 73,623 × 4.108 × 10⁻⁴ = **119.75 MPa**. That equals 120 − 600 × 4.108 × 10⁻⁴: the point is back on the yield surface.

**Why the softening does not break this step.** The equation divides by 3G + H. Our H is negative, but 3G (73,623 MPa) is far larger than |H| (about 440–1,090 MPa at the study point), so 3G + H stays strongly positive. The local step is well behaved. The *structure* can still localise (Section 3.8).

## 3.6 The slope HARD and the consistent tangent

**The slope.** Both the Newton step and the tangent need H = dσ_y/dε̄_p (called `HARD` in the code). Our USERMAT computes it **analytically**, using the **chain rule** through Equation 1's strain term and through both tanh layers (tanh′ = 1 − tanh²), and then averages over the five members. It matches finite differences (numerical slopes) to 3 × 10⁻⁹ (numbers.json: VerSlopeErr).

**The consistent tangent (material Jacobian).** ANSYS builds its tangent stiffness matrix from a material matrix at every integration point. If that matrix is the exact derivative of the stress update the code actually performs, it is called **consistent** (or algorithmic), and Newton–Raphson converges **quadratically** (the error roughly squares each iteration). For J2 radial return:

> C_alg = K I⊗I + 2Gθ I_dev + [3GH/(3G + H) − 3Gθ] f⊗f, with θ = σ_y/q_trial and f = s_trial/q_trial

Here K is the bulk modulus, I⊗I and I_dev are standard matrix operators (volumetric and deviatoric parts), and f is the flow direction. Our routine builds it in `JCPRM` (variables `EFFG`, `EFFLAM`, `EFFHRD`) and returns it in `dsdePl`. It matches finite differences to 1 × 10⁻¹⁰ (numbers.json: VerTangentErr). In a simple tension test this matrix reduces to the single number Et = EH/(E + H).

**Important:** the tangent controls only *how fast* ANSYS converges. The stress itself comes from the return mapping.

## 3.7 Inputs, state variables and flags

**Material constants (TB,USER):**

| No. | Meaning | Study-point value |
|---|---|---|
| 1 | temperature (°C) | 100 |
| 2 | strain rate (s⁻¹): a fixed condition, not computed from the analysis | 10⁻⁴ |
| 3 | density (kg/m³), giving φ = 1 − ρ/2700 | 2592 |
| 4 | G (MPa): the model input and the elastic shear modulus | 24541 |
| 5 | Poisson's ratio ν: **assumed** (not in the data) | 0.33 |
| 6 | 0 = temperature from constant 1; 1 = from the analysis | 0 |
| 7 | optional separate elastic G (0 = use constant 4) | 0 |

The elasticity follows from G and ν: E = 2G(1 + ν) = 2 × 24541 × 1.33 = **65,279 MPa** at the study point.

**State variables (TB,STATE):** SVAR1 = EQPS; SVAR2 = current flow stress; SVAR3 = range flag; SVAR4 = Newton iterations.

**Range flags** (added together and kept for the whole history):
- **1** = EQPS above 0.0999. Beyond the data the flow stress is held constant, as a perfectly plastic extension.
- **2** = temperature, rate, density or G outside the data range.
- **4** = 200 < T ≤ 300 °C, where there are no data.

Conditions outside the data are **flagged, not clamped** (decision U3), so any extrapolation is visible. Below EQPS = 0.0002, the flow stress is held at its value there: **136.06 MPa** at the study point. That is the **initial yield stress**.

**The ANSYS input lines** (from `umat/README.md`):

```
TB,USER,1,1,7              ! material 1, 1 temperature, 7 constants
TBTEMP,0
TBDATA,1,100,1.0E-4,2592,24541,0.33,0
TBDATA,7,0
TB,STATE,1,,4              ! 4 state variables
```

## 3.8 How it was made, checked and used

**Made from the locked model, not refitted (decision U1).** The script `scripts/write_umat.py` reads the weights and constants from `equation.json` and writes them into Fortran templates. The result is `umat/jc_pinn_usermat3d.F`.

**Verified offline** (`scripts/verify_umat.py`, with the gfortran compiler and a test driver):

| Check | Result |
|---|---|
| Flow stress, Fortran vs Python, 2,000 points | relative difference 2 × 10⁻¹⁵ |
| Slope vs finite differences | 3 × 10⁻⁹ |
| Tangent vs finite differences | 1 × 10⁻¹⁰ |
| Range flags | all 5 cases correct |

**Built and run in ANSYS.**
- It was compiled with the Intel **ifx** Fortran compiler (2026.2) and Visual Studio 2019 Build Tools into **usermatLib.dll**.
- The environment variable **ANS_USER_PATH** tells ANSYS where to find it.
- **Single-element test:** one SOLID185 brick (an 8-node linear element) was pulled to a strain of 0.12 at the study point in MAPDL 2024 R1. Over **240 substeps** the stress matched the offline result to **1.2 × 10⁻⁵ MPa**; the final stress was 75.41 MPa at EQPS 0.1188 (numbers.json: SeMaxDiff, SePoints, SeSFinal).
- These checks are **verification** (the code solves our model correctly), not **validation** (the model matches reality). Nothing is experimentally validated.

**Where it was used.**

1. **The bracket.**
   - Set-up: both mounting faces fixed; the pin load +P_y imposed as **UY = +2 mm on the upper half of the Ø10 mm bore**; displacement control.
   - Result: the reaction peaks at **100.5 kN** at UY = 1.150 mm, then falls to **86.3 kN** at 2 mm.
   - Comparison on the same mesh: an elastic material reaches 281.5 kN at 2 mm, and the hardening Workbench EP material 220.5 kN.
   - Check: the initial stiffness ratio, 120.0/140.8 = 0.852, equals 65,279/76,600, the ratio of the elastic moduli.
2. **The porosity runs:** −0.17 % (density only) and −3.38 % (G coupled) on the peak (Part 1.7).
3. **The mesh study.**
   - Halving the element size (7,304 → 58,432 elements) changed the stiffness by only −0.11 % but the peak by **−9.8 %** (to 90.6 kN).
   - With the hardening EP material, the same refinement changed the force by at most 0.7 %.
   - So the cause is the softening. Strain **localises** (collects in a narrow band one element wide), and our law has no **length scale** to fix the band's width. The post-yield forces are therefore **mesh dependent**.
   - Regularisation (giving the law a length scale) would be needed to remove this.
4. **The crack study:** the collapse loads of the cracked section (Part 4.6).

## 3.9 Limits of the USERMAT

- The data's strain is total strain, which we read as plastic strain (decision M4), and ν = 0.33 is assumed.
- The strain rate is a fixed constant, not computed from the local deformation.
- There is no regularisation of softening, so post-yield results depend on the mesh.
- The thermal tangent terms are zero, so it is not meant for coupled thermal–structural analysis.
- Only `usermat3d` is provided (3D, plane strain, axisymmetric). Plane stress, beams and shells are not.

## Terms for Part 3

| Term | Meaning |
|---|---|
| FEM / FEA | Finite-element method / analysis |
| Element, node, mesh | A small piece of the part; a point where displacements are unknown; all elements together |
| SOLID186 / SOLID185 / PLANE183 | 20-node quadratic 3D brick / 8-node linear 3D brick / 8-node quadratic 2D element |
| Degree of freedom (DOF) | An unknown displacement component at a node |
| Shape functions | Functions that interpolate displacement inside an element |
| Integration (Gauss) point | A point inside an element where the material law is evaluated |
| Equilibrium | Internal forces balance external loads: ∇·σ + b = 0 |
| Newton–Raphson, residual, convergence | Iterative solution; out-of-balance force; reaching a tiny residual |
| Substep | A small load increment |
| ANSYS MAPDL / Workbench | ANSYS's command solver / graphical environment |
| UPF | User Programmable Features in ANSYS |
| USERMAT / UMAT | User material subroutine in ANSYS / in Abaqus |
| State variables | Stored history at each point (EQPS, flow stress, flag, iterations) |
| J2 (von Mises) plasticity | Yield when the von Mises stress reaches the flow stress |
| Deviatoric / hydrostatic stress | Shape-changing part / pressure part |
| EQPS (ε̄_p, p) | Equivalent plastic strain |
| Hardening modulus H, tangent modulus Et | Slope dσ_y/dε̄_p; slope against total strain, EH/(E + H) |
| Trial state, return mapping, radial return | Elastic guess; bringing it back to the yield surface; along a straight line in deviatoric space |
| Safeguarded Newton, bisection | Newton steps kept inside a safe range; halving the range |
| keycut | Flag asking ANSYS to cut the step |
| Consistent tangent (material Jacobian), dsdePl | The exact derivative of the stress update; its array name in the USERMAT |
| Chain rule | Differentiating a function of a function |
| Range flag | 1 strain beyond data, 2 input outside data, 4 temperature 200–300 °C |
| Verification / validation | Code solves the model correctly / model matches reality |
| Displacement control | Imposing a displacement and reading the force, so the force can pass a peak |
| Localisation, length scale, regularisation | Strain collecting in a narrow band; a material length that sets its width; adding that length to the law |
| Mesh dependence | Results that change when the element size changes |

---

# Part 4. Critical flaw length (CL)

## 4.1 What it is

**CL means critical flaw length**, not "coefficient of lift" (decision S3). A **flaw** is a crack or crack-like defect.

> The **critical flaw length** is the longest crack of a given type, at a given place, that a part can carry under a given load without failing.

A crack shorter than CL is safe at that load; a crack of length CL fails. CL depends on the **load** (a higher load gives a shorter CL), the **material's toughness** (a tougher material gives a longer CL) and the **geometry** (where the crack is and how the part carries load).

Our CL is a **static** critical crack size: it answers "would this crack fail under this load once?" It is not a **fatigue life** (how many load cycles it takes for a crack to grow to that size).

## 4.2 Background: fracture mechanics in plain steps

- **Why cracks matter.** The stress at a crack tip is, in theory, infinite in a linear elastic material. So the usual "stress < strength" check does not work. Fracture mechanics uses a different measure.
- **Crack modes.** Mode I is **opening** (pulled apart, normal to the crack); mode II is sliding; mode III is tearing. Our fillet crack is mode I.
- **Stress intensity factor K_I.** It measures how strongly the crack tip is loaded:

  > **K_I = Y σ √(πa)**

  σ is the remote stress that opens the crack (MPa); a is the crack length (m); Y is a **geometry factor** (about 1.12 for a small edge crack). The unit is **MPa√m**.
- **Fracture toughness K_IC.** It is the material's resistance to crack growth: the K_I at which a crack starts to run. It is measured in standard tests. For LPBF AlSi10Mg the literature gives about 36–50 MPa√m (Section 4.5).
- **Critical crack length.** Fracture occurs when K_I = K_IC, so a_c = (1/π)(K_IC/Yσ)².
- **Plastic zone and validity.** Near the tip the metal yields in a small **plastic zone**. Its Irwin size is r_p = (1/2π)(K_I/σ_y)². The simple formula above (**linear elastic fracture mechanics, LEFM**) is valid only if this zone is small compared with the crack and the part (**small-scale yielding**).
- **Failure assessment diagram (FAD).** When the section also yields a lot, we must check **fracture and plastic collapse together**. Standards such as **BS 7910** do this with a FAD (Section 4.7).

**Worked example (illustration).** With K_IC = 40 MPa√m, Y = 1.12 and σ = 136 MPa: a_c = (1/π)(40/(1.12 × 136))² = 0.0220 m = **22.0 mm**. But the plastic zone is r_p = (1/2π)(40/136)² = **13.8 mm**, more than half the crack length. LEFM is not valid here. This is why we used a FAD.

## 4.3 Background: the aircraft rules behind the load

- **Limit load:** the largest load expected in service.
- **Ultimate load = 1.5 × limit load** (factor of safety; US rules 14 CFR §25.303).
- **Fitting factor 1.15:** an extra factor for fittings such as brackets (§25.625).
- **Damage tolerance (§25.571(b)):** a structure with a crack must still carry **limit load**, treated as ultimate, with **no extra 1.5 factor**. This is a **residual-strength** check: the strength left with the crack present.

So the right load for a critical-flaw-length check is the limit load.

## 4.4 Our load: 35.9 kN (decision F2)

We have no aircraft or wing-loads analysis, so there is no service load. We used the largest limit load **the bracket itself can carry** (its **capability**):

> **P_L = min( σ_y/k_vm , P_peak/(1.5 × 1.15) ) = min( 136.06/3.788 , 100.5/1.725 ) = min( 35.92 , 58.3 ) = 35.9 kN**

- σ_y = 136.06 MPa: the JC-PINN flow stress at first yield at the study point.
- k_vm = 3.788 MPa per kN: how fast the elastic von Mises stress at the **R10 fillet** rises with the pin load. The R10 fillet is the rounded inner corner (radius 10 mm) where the two arms meet; it is the most stressed real feature of the bracket.
- So **35.9 kN is the pin load at which the R10 fillet first yields.** The other bound (58.3 kN) is higher, so first yield governs.
- **41.3 kN** (35.9 × 1.15) was used as a stricter sensitivity check.

## 4.5 The toughness: 36–50 MPa√m (decision F1)

We used **K_mat = 36, 40 and 50 MPa√m**, taken from published tests of LPBF AlSi10Mg (report p. 24): Hitzler et al. 40–60 MPa√m; AlRedha et al. 35.9, 40.5 and 49.8 MPa√m (depending on orientation); Paul et al. lower, about 20–30 MPa√m. **K_mat** is the toughness value used in an assessment. No published relation between K_IC and porosity was found, so the same band is used at every porosity. Porosity therefore acts on CL only through the stiffness and the collapse load.

## 4.6 The 2D cracked-section model

- **Why 2D.** The bracket is a straight 40 mm thick **extrusion** (the same profile through its thickness). So its x–y section represents it, solved in **plane strain**: the strain through the thickness is assumed zero, which suits a thick part.
- **Elements:** **PLANE183**, 8-node quadratic 2D elements; 2 mm in size away from the crack.
- **The crack:** a through-thickness **edge crack** starting at the point of highest tension on the R10 fillet, (31.15, 14.34) mm, perpendicular to that tension. **Ten lengths: a = 1, 2, 4, 6, 8, 12, 16, 20, 25 and 30 mm.** The crack line leaves the section at about 39 mm.
- **Quarter-point (singular) elements** at the crack tip (ANSYS `KSCON`): moving the mid-side nodes next to the tip to the quarter points makes the element reproduce the crack-tip stress field exactly.
- **K_I by the interaction integral** (ANSYS `CINT`): a method that extracts K_I from the FE solution using integrals around the tip. It was evaluated on 6 rings (contours), which agreed within 0.3 %.
- **k(a) = K_I/P**, the stress intensity per kN of pin load (complete-study-guide.md §49.1, from `fad_cl.json`):

| a (mm) | 1 | 2 | 4 | 8 | 16 | 25 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| k (MPa√m per kN) | 0.199 | 0.245 | 0.289 | 0.341 | 0.439 | 0.543 | 0.577 |

- **Collapse load P_C(a, φ):** the peak reaction of the cracked section in **JC-PINN USERMAT runs** at φ = 0, 4 and 7.85 % (G coupled by D5). Here the USERMAT is used again.

## 4.7 The BS 7910 failure assessment diagram

The FAD checks two ways of failing at once:

- **Fracture**, through the toughness ratio **K_r = K_I/K_mat = k(a)·P/K_mat**.
- **Plastic collapse**, through the load ratio **L_r = P/P_C**.

The **Option 1 curve** is the limit:

> **f(L_r) = (1 + ½L_r²)^(−½) × [0.3 + 0.7 e^(−μL_r⁶)]**, with μ = min(0.001E/σ_y, 0.6)

The curve is cut off at L_r = 1, because a softening material carries no load above its peak. A point (L_r, K_r) **inside** the curve is safe; on the curve it fails. The **residual strength P_f** is the load at which the point reaches the curve. The **reserve factor** is P_f/P_L.

**Worked example: the weakest case** (a = 30 mm, φ = 7.85 %, K_mat = 36 MPa√m; numbers.json):
1. k = 0.5774 MPa√m per kN; P_C = 49.96 kN; μ = 0.462.
2. At P = 35.9 kN: K_I = 0.5774 × 35.9 = **20.73 MPa√m**; K_r = 20.73/36 = **0.576**.
3. L_r = 35.9/49.96 = **0.719**; f(0.719) = **0.853**.
4. 0.576 < 0.853, so the point is inside the FAD: **safe**.
5. It reaches the curve only at **P_f = 44.80 kN**. The reserve factor is 44.80/35.9 = **1.248**, also above 41.3 kN.

## 4.8 The result

> At the 35.9 kN limit load, **no crack up to 30 mm fails, at any porosity, for any K_mat from 36 to 50 MPa√m. So CL > 30 mm.** The bracket is limited by **yield**, not by **fracture**.

**Why "> 30 mm" and not a number.** The longest crack we modelled (30 mm) survived. We know CL is longer than 30 mm, but not by how much. It is a **bound**, not a value.

**Residual strength against crack length** (K_mat 40, first peak, kN; `crack2d_2026-11-20/README.md`):

| a (mm) | 0 | 8 | 16 | 25 | 30 |
|---|---:|---:|---:|---:|---:|
| φ = 0 % | 89.26 | 83.48 | 72.98 | 57.96 | 47.79 |
| φ = 4 % | 88.01 | 82.64 | 72.49 | 57.44 | 47.29 |
| φ = 7.85 % | 87.27 | 81.86 | 72.02 | 56.94 | 46.85 |

**CL at loads above the limit load** (a sensitivity study, K_mat 40, mm):

| Load (kN) | 50 | 60 | 70 | 80 |
|---|---:|---:|---:|---:|
| φ = 0 % | 28.91 | 23.93 | 18.17 | 10.66 |
| φ = 7.85 % | 28.44 | 23.45 | 17.55 | 9.52 |

**How porosity acts:** the limit load falls by 2.3 % (36.25 → 35.43 kN), the 30 mm residual strength by about 2.0 %, and above the limit load CL shortens slightly (at 80 kN, from 10.66 to 9.52 mm).

## 4.9 Checks and caveats

- **35.9 kN is a capability bound, not a service load.**
- **First yield is not mesh converged:** the 2.5 mm mesh gives about 28.5 kN. A lower limit load only makes CL longer, so our conclusion is conservative.
- **The 2D section vs the 3D model:** the 2D section collapses 12.4 % lower than 3D (conservative). But its fillet tension per kN is 5.0 % lower (not conservative). Raising every K_I by 5.2 % still leaves the weakest case at 43.3 kN, above 41.3 kN.
- **Lower toughness:** if K_IC were 20 MPa√m (outside the chosen band), CL at 35.9 kN would be about **23.4–23.5 mm** at every porosity.
- The collapse loads scatter by about ±3 % because the material softens.
- It is a static check on simulated material data, with literature toughness and no K_IC(φ). It is not a fatigue or crack-growth assessment, and nothing is experimentally validated.
- **What would turn the bound into a value:** a service load from a wing-loads analysis, a measured K_IC(φ), and a 3D crack model with a mesh-converged limit load.

## 4.10 Where CL is used in practice (Background)

In aircraft design, **damage tolerance** assumes that cracks exist and plans for them. Engineers use the critical crack length, together with a fatigue crack-growth law (the Paris law, da/dN = C(ΔK)^m), to set **inspection intervals**: a crack must be found by inspection before it can grow to its critical length. For printed parts, the largest pore found by CT scanning could be treated as the initial flaw. Our project gives the static end point of that chain (CL > 30 mm at limit load), not the growth part.

## Terms for Part 4

| Term | Meaning |
|---|---|
| Flaw | A crack or crack-like defect |
| Critical flaw length (CL) | Longest crack that does not fail at a given load |
| Mode I | Crack opening under tension normal to its faces |
| Stress intensity factor K_I | Crack-tip loading, Yσ√(πa) (MPa√m) |
| Geometry factor Y | Correction for crack shape and part geometry |
| Fracture toughness K_IC, K_mat | Material's resistance to crack growth; the value used in an assessment |
| LEFM | Linear elastic fracture mechanics (valid with a small plastic zone) |
| Plastic zone (Irwin) | Yielded region at the crack tip, r_p = (1/2π)(K/σ_y)² |
| Small-scale yielding | Plastic zone much smaller than the crack and the part |
| Limit / ultimate load | Largest service load / 1.5 × limit |
| Fitting factor | Extra 1.15 factor for fittings |
| Damage tolerance | The cracked structure must still carry limit load |
| Residual strength P_f | Load the cracked part can still carry |
| Capability-based limit load | Our 35.9 kN: the pin load at first yield of the R10 fillet |
| R10 fillet | The rounded inner corner (radius 10 mm) where the arms meet |
| Plane strain | No strain through the thickness; for thick parts |
| Edge crack | A crack starting at a free surface |
| Quarter-point element | Element that reproduces the crack-tip singularity |
| Interaction integral (CINT) | FE method that extracts K_I around the tip |
| k(a) | K_I per kN of load for crack length a |
| Collapse load P_C | Peak load of the cracked section (from USERMAT runs) |
| FAD, BS 7910 Option 1 | Failure assessment diagram; the standard curve used |
| K_r, L_r | Fracture ratio K_I/K_mat; collapse ratio P/P_C |
| Reserve factor | P_f ÷ assessment load |
| Paris law | Fatigue crack growth per cycle, da/dN = C(ΔK)^m |

---

# Part 5. Putting it together

```
 1. LPBF printing leaves pores ──► porosity φ = 1 − ρ/2700 (0, 3, 7.85 %; study point 4 %)
 2. 73 simulations give Svm(E11) at T, ε̇, ρ, G
 3. JC-PINN: σ̂ = Equation 1 × exp(δ)  ──► test error 0.439 MPa; porosity effect 0.31 % (data 0.34 %)
 4. USERMAT: return mapping + consistent tangent ──► verified to 1.2e-5 MPa in MAPDL 2024 R1
 5. Bracket: UY = +2 mm on the upper half of the bore ──► peak 100.5 kN; porosity −0.17 % / −3.38 %;
    mesh −9.8 % (softening localises)
 6. First yield at the R10 fillet ──► limit load 35.9 kN
 7. 2D crack + USERMAT collapse loads + BS 7910 FAD ──► CL > 30 mm at every porosity (K_mat 36–50)
```

## If you are asked for each idea in one minute

**Porosity.** Porosity is the fraction of a part's volume that is pores. LPBF leaves gas pores, keyhole pores and lack-of-fusion voids. They reduce the load-bearing area and the stiffness, concentrate stress, and start cracks. In our data porosity enters through density, φ = 1 − ρ/2700 (0, 3 and 7.85 %; our study point is 4 %). Density alone lowers the simulated stress by only 0.34 %, though consistently in all 72 pairs. G acts 16 times more strongly. With the assumed Voigt rule G = 25300(1 − φ), the bracket's peak drops 3.38 %, a lower estimate.

**JC-PINN.** It is our material model. A modified Johnson–Cook law (Equation 1, with a minus sign for softening and factors for G and porosity) is multiplied by a correction exp(δ) from a 5–16–16–1 tanh network (385 parameters, five members). The last layer starts at zero, so the untrained model is exactly Equation 1. It was selected on 36 training cases (physics weight λ = 0 won), locked with a SHA-256 fingerprint, and scored once on 37 test cases: 0.439 MPa, 17 times better than Equation 1 alone. A control without Equation 1 was slightly better, so Equation 1 gives interpretability, not accuracy.

**USERMAT.** It is ANSYS's user-material subroutine (UMAT is the Abaqus name). Ours, generated in Fortran from the locked weights, is called at every integration point. It does an elastic trial, checks yield against the JC-PINN flow stress, and returns radially by solving q_trial − 3GΔp − σ_y(p + Δp) = 0 with a safeguarded Newton method. It returns the stress, the consistent tangent and the state variables. It was verified to 2e-15 offline and 1.2e-5 MPa in MAPDL 2024 R1, and used for the bracket, whose force peaks at 100.5 kN and is mesh dependent after yield.

**Critical flaw length.** It is the longest crack the bracket can carry at a given load. We used the damage-tolerance limit load, 35.9 kN (first yield at the R10 fillet). A 2D plane-strain crack at the fillet gave K_I by the interaction integral, USERMAT runs gave the collapse load, and the BS 7910 failure assessment diagram combined them with K_mat = 36–50 MPa√m. Every crack up to 30 mm survives (weakest 44.80 kN, reserve factor 1.248), so CL > 30 mm: a bound, not a value.
