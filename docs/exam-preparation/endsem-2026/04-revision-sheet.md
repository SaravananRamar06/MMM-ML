# Revision sheet: Team 8, ME5127 end-semester, 3 December 2026

Two pages. Read it last, just before the exam. Sources: `report/numbers.json` (key in brackets), the submitted report (p.) and the files named. Full answers: [`02-part-b-question-bank.md`](02-part-b-question-bank.md).

## The project story (open any answer with this)

1. We studied how porosity affects an LPBF AlSi10Mg aircraft wing-rib bracket (40 mm thick, about 231.5 × 230 mm, Ø10 mm pin bore).
2. The instructor supplied 73 simulated stress–strain curves (Svm against E11) at different T, ε̇, density ρ and shear modulus G.
3. Density stands for porosity: φ = 1 − ρ/2700 (0, 3 and 7.85 %); our study point is φ = 4 %.
4. Every curve softens, so our modified Johnson–Cook law (Equation 1) has a minus sign, plus G and porosity factors.
5. Equation 1 cannot change curve shape, so a small network multiplies it: σ̂ = σ_JC·exp(δ), 5–16–16–1 tanh, 5 members.
6. We selected it on the 36 training cases only, locked it with a hash, and scored it once on 37 test cases: 0.439 MPa (17 times better than Equation 1).
7. A control without Equation 1 did slightly better: Equation 1 gives interpretability, not accuracy.
8. We generated an ANSYS USERMAT from the locked weights (J2 radial return, consistent tangent), verified to 1.2e-5 MPa in MAPDL 2024 R1.
9. The bracket (UY = +2 mm on the upper half of the bore) peaks at 100.5 kN and softens. Porosity lowers the peak by 0.17 % (density only) or 3.38 % (G coupled, a lower estimate); halving the elements lowers it by 9.8 %.
10. A 2D crack check (BS 7910 FAD) gives CL > 30 mm at the 35.9 kN limit load; nothing is experimentally validated.

## 15 formulas to write from memory

1. φ = 1 − ρ/2700; G(φ) = 25300(1 − φ) MPa (Voigt upper bound, D5); E = 2G(1 + ν), ν = 0.33 assumed.
2. σ_JC = [A − Bεⁿ][1 + C ln(ε̇/10⁻⁵)][1 − T*ᵐ][G/25300]^q[1 − φ]^r, T* = (T − 30)/(600 − 30).
3. σ̂ = σ_JC·exp(δ); ensemble σ̂ = exp((1/5)Σ_k[ln σ_JC,k + δ_k]) (geometric mean).
4. Parameters: (5·16 + 16) + (16·16 + 16) + (16 + 1) = 96 + 272 + 17 = 385; × 5 members with 7 constants each = 1,960.
5. RMSE_i = √[(1/120)Σ(σ̂ − σ)²]; R² = 1 − SSE/SST; score = ½(CV + mean of 9 group hold-outs).
6. Loss L = (1/N)Σ((σ̂ − σ)/s_y)² + λ(1/M)ΣR² + (α/N)ΣW² (selected λ = 0, α = 1).
7. von Mises q = √(3/2 **s**:**s**); yield f = q − σ_y(ε̄_p) ≤ 0; flow d**ε**_p = dλ(3/2)**s**/q.
8. Return mapping: g(Δp) = q_tr − 3GΔp − σ_y(p_n + Δp) = 0; Newton Δp ← Δp + g/(3G + H); **s**_new = (σ_y/q_tr)**s**_tr.
9. Consistent tangent: C_alg = K **I**⊗**I** + 2Gθ 𝕀_dev + [3GH/(3G + H) − 3Gθ] **f**⊗**f**, θ = σ_y/q_tr, **f** = **s**_tr/q_tr.
10. Tangent modulus Et = EH/(E + H); H = dσ_y/dε̄_p < 0 for us.
11. Chain-rule slope: d ln σ_k/dp = −nBpⁿ⁻¹/(A − Bpⁿ) + dδ_k/dp; H = σ̂·mean_k(d ln σ_k/dp).
12. K_I = Yσ√(πa); a_c = (1/π)(K_IC/Yσ)²; Irwin r_p = (1/2π)(K_I/σ_y)².
13. P_L = min(σ_y/k_vm, P_peak/(1.5 × 1.15)) = min(136.06/3.788, 100.5/1.725) = 35.9 kN.
14. FAD: K_r = kP/K_mat, L_r = P/P_C, f(L_r) = (1 + ½L_r²)^(−½)[0.3 + 0.7e^(−μL_r⁶)], μ = min(0.001E/σ_y, 0.6), L_r ≤ 1.
15. Background: Hall–Petch σ_y = σ₀ + k_y d^(−½); Taylor σ = MαGb√ρ_d; localisation energy ≈ h∫σdε_p.

## 25 project numbers

| # | Number | Meaning | Source |
|---|---|---|---|
| 1 | 73; 36 / 37 | simulations; train/test split by case (seed 42) | numbers.json: TrainCases, TestCases |
| 2 | 120 points, E11 0.0002–0.0999 | resampled grid per curve | `configs/jc_pinn.json` |
| 3 | φ 0, 3, 7.85 %; 4 % = ρ 2592, G 24541 | porosity levels; the study point | report p. 11 |
| 4 | 385; 1,960 | parameters per network; numbers in the whole model | numbers.json: Params |
| 5 | **0.439 MPa** | JC-PINN mean curve RMSE on 37 test cases | numbers.json: TestMean |
| 6 | 0.99952; 94.9 % | test R²; points within ±1 MPa | numbers.json: TestRsq, TestWithinOne |
| 7 | 7.37 MPa; 17× | Equation 1 alone on test; improvement factor | numbers.json: TestEq, Improvement |
| 8 | 6.235 vs 11.90 MPa | unseen T/rate groups: JC-PINN vs plain MLP | numbers.json: SelGroups, SingleGroups |
| 9 | 0.338; 0.143 MPa | test error of the control (no Equation 1); of the plain MLP | numbers.json: CtrlTest, SingleTest |
| 10 | 4.166; λ = 0 | selection score of the winner; its physics weight | numbers.json: SelScore |
| 11 | A 148.77, B 526.23, n 0.828, C 0.0292, m 1.11, q 0.717, r 0 | Equation 1 alone, calibrated | numbers.json: EqA … Eqr |
| 12 | 0.34 % (72/72 pairs); 5.45 % | density effect φ 0 → 7.85 %; G effect (16×) | numbers.json: PorData, PorG |
| 13 | 136.06 MPa | initial flow stress at the study point (USERMAT yield) | numbers.json: ClStudyFlowStress |
| 14 | 2e-15; 1.2e-5 MPa | Fortran vs Python; MAPDL single element vs offline | numbers.json: VerStressErr, SeMaxDiff |
| 15 | 7,304 SOLID186, ~5 mm | bracket mesh (hexahedra + 64 wedges) | numbers.json: MeshElemCoarse |
| 16 | 140.8 / 120.0 kN/mm; 0.852 | elastic / USERMAT stiffness; ratio = 65,279/76,600 | numbers.json: BrElasticStiff, BrUsermatStiff |
| 17 | 100.5 kN at 1.150 mm; 86.3 kN | JC-PINN peak; reaction at 2 mm | numbers.json: BrUsermatPeakkN, BrUsermatFinalkN |
| 18 | 281.5 / 220.5 kN | elastic / EP reaction at 2 mm | numbers.json: BrElasticFinalkN, BrEpFinalkN |
| 19 | −0.17 % / −3.38 % | bracket peak, φ 0 → 7.85 %: density only / G coupled (lower estimate) | numbers.json: PorDensPeakChangePct, GphiPeakChangePct |
| 20 | −9.8 % (90.6 kN); ≤ 0.7 % | peak change on halving the elements; EP control | numbers.json: BrMeshPeakChangePct, MeshEpMaxChangePct |
| 21 | 102 of 7,304 | elements past ε̄_p = 0.0999 at 2 mm (none before the peak) | numbers.json: BrUsermatFlagged |
| 22 | 35.9 kN; 41.3 kN | limit load (first yield at the R10 fillet); × 1.15 | numbers.json: ClLimitkN, ClLimitFFkN |
| 23 | 36–50 MPa√m | K_mat band from the literature, same at every φ | numbers.json: ClKmatLow, ClKmatHigh |
| 24 | CL > 30 mm; 44.80 kN, RF 1.248 | result; weakest case (30 mm, φ 7.85 %, K 36) | numbers.json: ClWeakPfkN, ClMinRF |
| 25 | H ≈ −579 MPa; 3G = 73,623 MPa | softening slope at ε̄_p = 0.05; so 3G + H > 0 | sensitivity_study_point.json |

## The 8 most likely questions, with 2-line answers

1. **What is the consistent tangent (Et, material Jacobian) in your USERMAT?** (Q1, Q3)
   C_alg = ∂Δσ/∂Δε of the discrete radial return, returned in `dsdePl` (built as `DDSDDE` from `HARD` = dσ_y/dε̄_p); uniaxially Et = EH/(E + H) < 0 for us. ANSYS assembles it into K_t = Σ∫BᵀC_alg B dV for Newton–Raphson; verified to 1e-10.
2. **How is the ML law put into the USERMAT? Flowchart.** (Q2)
   Locked `equation.json` → `write_umat.py` fills a Fortran template → offline check (2e-15) → compile with ifx → TB,USER in MAPDL → single element (1.2e-5 MPa) → bracket. Each call: trial stress → JC-PINN σ_y, H → radial return → stress, tangent, state variables.
3. **How are the pores (heterogeneous microstructure) represented in FEM?** (Q8)
   Homogenised, not meshed: porosity enters as ρ (φ = 1 − ρ/2700) and G in the JC-PINN flow stress and E = 2G(1 + ν), uniform per run. Lost: pore size, shape, location and stress concentration.
4. **Explain the effect of mesh size and type (9 marks).** (Q12)
   Halving the elements: stiffness −0.11 %, peak −9.8 %, EQPS 0.12 → 0.32; EP control ≤ 0.7 %, so the softening localises into one-element bands (no length scale). Fix by regularisation (crack band, gradient/nonlocal); compare porosity cases only on the same mesh.
5. **Explain Figure 14 (9 marks).** (Q16)
   Different E (76,600 vs 65,279 MPa), yield (251 vs 136 MPa) and hardening sign: elastic 281.5 kN, EP 220.5 kN, JC-PINN peaks at 100.5 kN and falls. Checks: stiffness ratio 0.852 and stress ceiling 136.0 MPa; the peak is mesh dependent, not a strength.
6. **Rank strain, strain rate, temperature, density and G.** (Q36)
   Strain (−45 %) > temperature (−31 % over 30–200 °C) > strain rate (+25 % at the start, −16 % at the end) > G (+4 %; data 5.45 %) > density (+0.2 %; data 0.34 %). Reasons: softening, thermal activation, rate sensitivity, Taylor σ ∝ G.
7. **Porosity changes stress only 0.34 %: counter-intuitive? (9 marks)** (Q37)
   Yes (area estimate 7.85 %), but real in 72/72 pairs and reproduced (0.31 %); density was varied separately from G, which acts 16 times more. With G coupled the bracket peak falls 3.38 %, a lower estimate (Voigt bound).
8. **Explain the critical flaw length and "CL > 30 mm" (9 marks).** (Q40)
   2D plane-strain PLANE183 crack at the R10 fillet, K_I by interaction integral, collapse load from USERMAT runs, BS 7910 FAD at P_L = 35.9 kN (first yield), K_mat 36–50 MPa√m. Every crack to 30 mm passes (weakest 44.80 kN, RF 1.248), so CL > 30 mm: a bound, not a value.

**Say every time:** USERMAT (ANSYS), not UMAT (Abaqus). Not a blind test. Simulations, not experiments. Units user-confirmed, no generator documentation. Nothing validated above 200 °C. 100.5 kN is not a strength. CL > 30 mm is a bound.
