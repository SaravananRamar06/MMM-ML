# Previous-year paper: topics and weightage

**Team 8 · ME5127 · prepared 2 December 2026**

**Source:** the ME5127 sample paper of **3 December 2024** (24 pages, all read; the file is named "EndSem", although its page headers say "Mid-Semester Examination"). It lists 10 project teams: 1–7, 9, 11 and 12. Every question below is taken from that paper. The topic names and groupings are ours.

---

## 1. How the paper is built

| Part | What it is | Questions | Marks | Time | Share of paper |
|---|---|---|---|---|---|
| **A** | Case study on LOCA (loss-of-coolant accident in a nuclear reactor), the **same for everyone** | 5 × 5 points | **25** | 2 hours | **50 %** |
| **B** | Term-project questions, a **separate sheet for each team** | 4 × 4 points + 1 × 9 points | **25** | 1 hour | **50 %** |
| | **Total** | 10 | **50** | 3 hours (9:30–12:30) | 100 % |

- In Part A each question is worth **10 %** of the paper.
- In Part B each 4-point question is worth **8 %** of the paper, and the 9-point question **18 %**.

---

## 2. Part A: the case study (25 marks)

### 2.1 What you had to read (pages 1–13)

| Topic | Title in the paper |
|---|---|
| 1 | Light water reactor |
| 2 | Zirconium alloys in nuclear industry |
| 3 | Zirconium in nuclear fuel assembly |
| 4 | Fukushima nuclear disaster |
| 5 | Loss-of-coolant accident (LOCA) |
| 6 | Phases of Zirconium alloys |
| 7 | Microstructure of Zirconium alloys |
| 8 | Deformation mechanism in Zirconium alloys |
| 9 | LOCA data collected from experimental simulations |
| 10 | Sample LOCA simulation |

### 2.2 The five questions

| Q | What it asks | Marks | Share of paper | Course topic it tests |
|---|---|---|---|---|
| 1 | Which **microstructural features** may control LOCA, and how to put them into the macroscale LOCA simulation (with **length scales, choice of models and key governing equations**) | 5 | 10 % | Multiscale bridging: microstructure → component |
| 2 | Is it necessary to include **phase transformation** in LOCA simulations? If so, how, within the multiscale framework? | 5 | 10 % | Phase transformation and its modelling |
| 3 | Detail the **multiscale FEM simulation** for LOCA: geometry, boundary conditions, multiscale constitutive law, and the key output variables | 5 | 10 % | FE model set-up |
| 4 | If **ML is used for scale bridging**, what is the best ML model, and what are its **minimum performance requirements** for a highly sensitive accident condition? | 5 | 10 % | ML surrogate models and their requirements |
| 5 | Can LOCA be **avoided** with multiscale material modelling? If so how; if not, propose an **alternative** | 5 | 10 % | Engineering judgement and safety |

**Pattern:** microstructure → mechanism → FE model → ML → judgement. Part A tests the whole course chain on a new material system, so expect a **different case study** with the **same five question types**.

---

## 3. Part B: every question, by team (the raw data)

Marks: Q1–Q4 are 4 points each and Q5 is 9 points. The code in brackets is the topic in Section 4.

| Team | Q1 (4) | Q2 (4) | Q3 (4) | Q4 (4) | Q5 (9) |
|---|---|---|---|---|---|
| **1** | Explain an equation from the report, g(x) [EQ] | What is **Et** in the UMAT code; how calculated, where used [UM] | Write and describe the **Johnson–Cook** model [EQ] | Explain a quoted statement: "tetrahedral mesh of global seed size 5 …" [ME] | Literature says welded plates fail in the heat-affected zone, but your FEM shows almost uniform stress: why the discrepancy? (figure) [IR] |
| **2** | What is the **Jacobian** matrix for plasticity; how calculated, where used [UM] | How to account for **heterogeneous microstructure** in FEM [HM] | Minimum degree of a **polynomial** to capture the plastic response of an Al alloy [EQ] | Explain with a schematic and equation: "tetrahedral was chosen as it was easier to fit around the holes than hex" [ME] | Explain the grain-size effect on stress in your L-angle; why is it counter-intuitive and against Hall–Petch? (figure) [IR] |
| **3** | What is **Et** in the UMAT code [UM] | Is **temperature variation** included? If not, how did you analyse heat-pipe thermal efficiency? [FS] | **Heterogeneous microstructure** in FEM [HM] | Explain a quoted statement on the optimal grain size (10–20 µm) for copper heat pipes; how was thermal conductivity measured? [MP] | Explain a result from the report: the x and y values; is it reasonable, and if not, why? (figure) [IR] |
| **4** | What is **Et** in the UMAT code [UM] | The underlying reason for your constitutive law σ = (A + Bεⁿ)·ε̇ᵐ·dᴾ [EQ] | Compare **Hall–Petch** with your ML-derived equation; reasons for differences [EQ] | **Rank** strain, strain rate and grain size by sensitivity on plastic deformation [RK] | Justify the quoted "optimum grain size is 1 micron"; why not nano-size grains, and how would you include them? [IR] |
| **5** | What is the **Jacobian** matrix for plasticity [UM] | **Heterogeneous microstructure** in FEM [HM] | Your chosen **yield strength (300 MPa)**: is it compatible with your ML equation? If not, its effect on the FEM results [IC] | The observed effect of **grain size on plasticity** in your project [MP] | Explain the plots shown (ML-FEM at four strain rates) and list the key findings (figures) [IR] |
| **6** | Role of **dislocation density** in plastic deformation (equations and/or schematic) [MP] | Why **JC** for the ML part instead of a **polynomial**? [EQ] | What is **Et** in the UMAT code [UM] | Was geometrical **symmetry** used? If not, why? [FS] | Summarise the effect of strain rate and dislocation density on plasticity and stress distribution (figures) [IR] |
| **7** | Explain a quoted statement on finer grains and **toughness**; grain size vs toughness [MP] | The **material Jacobian** in the UMAT code [UM] | **Heterogeneous microstructure** in FEM [HM] | **Rank** strain, strain rate and grain size [RK] | Effect of **mesh size and type** on the sensitivity of grain size and strain rate on plastic deformation [ME] |
| **9** | Suggest an **alternative ML model** for a microstructure-sensitive law [ML] | How the ML law goes into the UMAT: **flowchart** [UM] | **Heterogeneous microstructure** in FEM [HM] | **Rank** strain, strain rate and grain size [RK] | Effect of **mesh size and type** on the sensitivity of grain size and strain rate [ME] |
| **11** | Compare **Taylor's equation** with your ML-derived equation; reasons for differences [EQ] | How the ML law goes into the UMAT: **flowchart** [UM] | **Heterogeneous microstructure** in FEM [HM] | **Rank** strain, strain rate and dislocation density [RK] | Effect of **mesh size and type** on the sensitivity of dislocation density and strain rate [ME] |
| **12** | Suggest an **alternative ML model** [ML] | How the ML law goes into the UMAT: **flowchart** [UM] | **Heterogeneous microstructure** in FEM [HM] | Your chosen **yield strength (300 MPa)**: compatible with your polynomial equation? Effect on the FEM results [IC] | Effect of **mesh size and type** on the sensitivity of grain size and strain rate [ME] |

---

## 4. Part B topics with weightage

Each of the 50 Part B questions is counted under **one** topic, so the marks add up to 250 (10 teams × 25).

- **Teams asked:** how many of the 10 teams got at least one question on the topic. It is the best guess of the chance that **our** sheet has it.
- **Expected marks per team:** the topic's total marks ÷ 10 teams. That is how many of a sheet's 25 marks the topic carried on average.

| Rank | Topic (code) | Teams asked (of 10) | Questions | Marks each | Total marks | Expected marks per team (of 25) | Share of Part B | Share of whole paper |
|---|---|---|---|---|---|---|---|---|
| 1 | **Interpreting your own results** (IR) | 6 | 6 | 9 | 54 | **5.4** | 21.6 % | 10.8 % |
| 2 | **Mesh: element type, size and sensitivity** (ME) | 6 | 6 | 4 or 9 | 44 | **4.4** | 17.6 % | 8.8 % |
| 3 | **User-material (UMAT) numerics** (UM) | **10** | 10 | 4 | 40 | **4.0** | 16.0 % | 8.0 % |
| 4 | **Heterogeneous microstructure in FEM** (HM) | 7 | 7 | 4 | 28 | 2.8 | 11.2 % | 5.6 % |
| 5 | **The constitutive equation** (EQ) | 5 | 7 | 4 | 28 | 2.8 | 11.2 % | 5.6 % |
| 6 | **Ranking the inputs** (RK) | 4 | 4 | 4 | 16 | 1.6 | 6.4 % | 3.2 % |
| 7 | **Microstructure–property physics** (MP) | 4 | 4 | 4 | 16 | 1.6 | 6.4 % | 3.2 % |
| 8 | **Input consistency: yield strength vs your ML equation** (IC) | 2 | 2 | 4 | 8 | 0.8 | 3.2 % | 1.6 % |
| 9 | **FE set-up choices: temperature, symmetry** (FS) | 2 | 2 | 4 | 8 | 0.8 | 3.2 % | 1.6 % |
| 10 | **Alternative ML model** (ML) | 2 | 2 | 4 | 8 | 0.8 | 3.2 % | 1.6 % |
| | **Total** | | **50** | | **250** | **25** | **100 %** | **50 %** |

### 4.1 What sits inside each topic

1. **Interpreting your own results (9 points, 6 teams).** The examiner picks your **weakest or most surprising** result and asks you to defend it:
   - a result that contradicts the literature (Team 1: uniform stress, but welds fail in the heat-affected zone);
   - a counter-intuitive trend (Team 2: against Hall–Petch);
   - "explain the x and y values; is it reasonable?" (Team 3);
   - justify a conclusion and its limits (Team 4: why not nano grains?);
   - explain plots and list key findings (Teams 5 and 6).
   - Five of the six came with a **figure from the team's own report** (Teams 1, 2, 3, 5 and 6).
2. **Mesh (6 teams).**
   - The **9-point question** for 4 teams (7, 9, 11, 12), always worded the same way: "effect of **mesh size and type** on the **sensitivity** of [microstructure variable] and strain rate on the plastic deformation".
   - A **4-point "explain this statement"** on the choice of element for 2 teams (1, 2: tetrahedral against hexahedral).
3. **UMAT numerics (all 10 teams; the only sure question).** Three variants:
   - **Et**: what it is, how it is calculated, where it is used (Teams 1, 3, 4, 6);
   - the **material Jacobian**: what it is, how calculated, where used (Teams 2, 5, 7);
   - **how the ML law goes into the UMAT, as a flowchart** (Teams 9, 11, 12).
4. **Heterogeneous microstructure in FEM (7 teams).** Almost word for word every time: "How is the heterogeneous microstructure accounted for within the FEM simulation?"
5. **The constitutive equation (5 teams, 7 questions).** Teams 1 and 4 got two each.
   - explain an equation from the report (Team 1);
   - write and describe Johnson–Cook (Team 1);
   - the reason for the chosen form (Team 4);
   - compare with **Hall–Petch** (Team 4) or **Taylor** (Team 11);
   - **JC against a polynomial** (Team 6);
   - the minimum polynomial degree (Team 2).
6. **Ranking (4 teams).** "Rank [strain, strain rate, microstructure variable] by sensitivity on plastic deformation, with reasoning."
7. **Microstructure–property physics (4 teams).**
   - the role of dislocation density (Team 6);
   - grain size and toughness (Team 7);
   - the observed grain-size effect (Team 5);
   - grain size and thermal conductivity (Team 3).
8. **Input consistency (2 teams).** "Your chosen yield strength (300 MPa): is it compatible with your ML equation? If not, its effect on the FEM results."
9. **FE set-up choices (2 teams).** "Is temperature variation included?" (Team 3) and "Was symmetry used? If not, why?" (Team 6).
10. **Alternative ML model (2 teams).** "Suggest an alternative ML model or approach for a microstructure-sensitive constitutive law."

---

## 5. Question styles (these overlap with the topics)

| Style | Teams | What to do |
|---|---|---|
| **"Explain/justify the following statement (taken from the report)"** | 1, 2, 3, 4, 7 (5 teams) | Know the exact sentences in our report and the evidence behind each |
| **A figure from the team's report is shown** | 1, 2, 3, 5, 6 (5 teams, all in the 9-point question) | Axes, trend, mechanism, "is it reasonable?", limits |
| **An equation from the team's report is shown** | 1, 4, 5, 11, 12 | Explain every term, compare with a textbook law, check the numbers |
| **"Explain with a schematic / flowchart / equations"** | 2, 6, 9, 11, 12 | Draw it: return-mapping flowchart, mesh sketch, mechanism sketch |
| **"Why this choice and not another?"** | 3, 4, 6 | Justify JC, the form of the law, symmetry, what was left out |

---

## 6. What this means for our sheet (Team 8)

Most likely first:

| Topic | Chance on our sheet (from the paper) | Our version of it | Where to revise |
|---|---|---|---|
| UMAT numerics | **10 of 10** | Et / H, the material Jacobian (`dsdePl`), or the ML law → USERMAT flowchart | Simple Q&A Q1–Q7; exam pack Section 2 |
| Heterogeneous microstructure in FEM | 7 of 10 | **Porosity**: homogenised through density and G; no explicit pores | Simple Q&A Q8–Q12 |
| Mesh | 6 of 10 (4 as the 9-point question) | SOLID186 bricks; 5 → 2.5 mm: stiffness −0.11 %, peak −9.8 %; softening localises; sensitivity of **porosity and strain rate** | Simple Q&A Q13–Q16; exam pack Section 3 |
| Interpreting our results | 6 of 10 (the 9-point question) | Force–displacement softening, the small porosity effect, the control beating the JC-PINN, the plain MLP, CL > 30 mm | Simple Q&A Q25–Q30 and Q36–Q43; exam pack Section 3 |
| The constitutive equation | 5 of 10 | Equation 1 against classic JC; JC against a polynomial; the JC-PINN | Simple Q&A Q17–Q23 |
| Ranking | 4 of 10 | strain ≈ temperature > strain rate > G > porosity | Simple Q&A Q24 |
| Quoted statements | 5 of 10 | Our report's key sentences | Exam pack Section 4 |
| Input consistency | 2 of 10 | EP card 251 MPa against our 136 MPa; elastic run 690 MPa | Simple Q&A Q31–Q32 |
| FE set-up choices | 2 of 10 | Fixed 100 °C; no symmetry; displacement on the upper half of the bore | Simple Q&A Q33–Q35 |
| Alternative ML model | 2 of 10 | Gaussian process, curve-shape network, RNN, Gurson + ML | Simple Q&A Q50 |
| Part A (case study) | 5 of 5, everyone | New material system; the same five question types | Exam pack Sections 5 and 6 |

**Bottom line:**

- Part A is half the paper and has a fixed pattern.
- In Part B, a UMAT/USERMAT question is certain. Heterogeneous microstructure, mesh and the equation are likely.
- The 9-point question is either **mesh sensitivity** or a **critical look at our own result**. Prepare both.
