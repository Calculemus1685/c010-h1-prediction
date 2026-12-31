# What can H1 predict when one energy is withheld?

Blind design, 2026-12-28. This plan uses the redacted grid and provenance in SCHEMA.md and SOURCE-CHAIN.md. Reference numbers follow the latter. No empirical fits or residuals entered the design.

## Inputs and split

Verify the sealed file mapping, byte counts and hashes against DATA-MANIFEST.tsv. Check headers, source and sample identifiers, locator uniqueness, exact decimal grid against SCHEMA.md, row counts, domains, structural zeros, missing y and rounded error sums as in code/extract.py. Reject contract failures. Join by exact numeric squared momentum transfer \(Q^2\) in GeV² and Bjorken \(x\). A digest of the canonical decimal grid and manifest entries can be embedded for offline checks. Keep every eligible row, with no translation, clipping or trimming. Use the printed dimensionless reduced cross section times its scale as \(s\). Require 1.018 once on LA22 and LA26 [4–6], unity elsewhere. Use \(y=Q^2/(110.4 E_p x)\) with proton energy \(E_p\) in GeV, and \(f=y^2/[1+(1-y)^2]\).

Construct five fixed linear forecasts. Each split stands alone. No target enters its own fit or tunes a nuisance. Reuse across tests and shared luminosities preclude counting them as independent replications.

- **A, primary.** All 62 liquid-argon (LAr) positron triplets. Predict 575 GeV from 460 and 920. For \(s=F_2-f F_L\), fit two unrestricted responses separately per key. Predict \(w s_{460}+(1-w)s_{920}\) with \(w=(f_{575}-f_{920})/(f_{460}-f_{920})\). This tests linearity in f. Here \(F_2\) is the inclusive response and \(F_L\) the longitudinal response. A small coefficient span can leave the longitudinal slope almost undetermined even with good interpolation.
- **A0.** Same training and targets, one constant per key (zero longitudinal response). Use the weighted mean of the two training rows. Report marginal T and p separately for the 15 LA22 and 47 LA26 keys as diagnostics for both forecasts, using the corresponding residual covariance submatrices. LA22 provides more leverage. A0 may interpolate well even when the endpoints disagree.
- **P.** In [1] all 65 SpaCal positron pairs predict 575 from 460 unchanged under zero longitudinal response. Two free responses saturate a pair. Exclude the 33 unmatched reduced-energy and 55 charge-symmetric 920 rows. To show sensitivity to overall calibration also report the mean log ratio \(\log(s_{575}/s_{460})\) at printed \(y_{460}\ge0.65\) minus that at \(y_{460}<0.35\), with equal weights within groups and standard error by first-order propagation. This diagnostic cancels constant relative normalisation. A positive contrast has the expected direction for enhanced suppression at high y.
- **S0 and S1.** At each of \(x=0.05,0.08,0.13,0.18\), train on all three LAr energies at \(Q^2=200,250,300,400,500\). Predict all 24 rows at 650 and 800 jointly. S0 fits constant \(F_2,F_L\) per x with columns \((1,-f)\). S1 adds one coefficient per x on \(\log[Q^2/(400\,\mathrm{GeV}^2)]\), meaning the logarithm of the ratio to 400 GeV². This tests an empirical drift in the inclusive response with common longitudinal response across scales. Keep the y dependence in both. The smaller SpaCal repeats lack three scales.

For A0, S0 and S1 use weighted least squares with fixed weights \(1/(\mathrm{stat}^2+\mathrm{unc}^2)\) from training percentages. These approximate relative precision locally and keep weights independent of measured central values. Check full column rank, record condition numbers and coefficient spans. Use QR or SVD. No positivity priors. Keep all fitted parameters, including unstable ones.

## Joint uncertainty

Call the forecast matrix H, and let \(D s=s_{target}-H s_{train}\) in consistent row order. Build the full measurement covariance V per analysis. Model independent centred Gaussian source amplitudes. Use the observed scaled s as the local reference for absolute errors, including target errors only in scoring. Divide percentages by 100. Put stat and unc variances on the diagonal plus independent rounding variance equal to the scaled last digit of sigma squared divided by 12. Add each signed error vector's outer product, preserving signs and structural zeros. Ignore aggregate columns and subdivisions of unc.

Share each detector column across energies within each release [1,4,5]. LAr bg is distinct from asym. Each reduced energy has 4% scale uncertainty, decomposed into common 0.5% and independent remainder in quadrature. Both LAr 920 tables share one scale of \(\sqrt{2.3^2+1.5^2(101.3^2+80.7^2)/182^2}\) percent independent of reduced beams. No scale fit. Only matched rows need covariance.

Repeat applicable forecasts with each single change below from baseline. Report shifts and any changed decisions. These probe assumptions without reconstructing the unknown covariance.

1. Split detector columns by energy, keeping shared runs at 920 together.
2. Share all 4% between reduced energies as a limiting case.
3. Use the full 1.5% period component at 920.
4. For all percentage conversions use a common training mean per key (per x for S), arithmetic over training rows. This checks artificial weighting of downward fluctuations by measured absolute errors.
5. Use printed y where available and nominal kinematics elsewhere.
6. For LAr add an independent scale per energy of 2.5% as a severe polarisation stress. The reported reduced-beam correction size [4] motivates this hypothetical stress. H1 supplies no corresponding residual error vector.

Separately remove the 1.018 correction alone and rebuild LAr cross sections and absolute errors. Quantify the change in predictions and scores. Exclude this superseded convention from the robustness criteria.

## Decisions and controls

For each forecast report residuals \(r=D s\), marginal pulls \(r_i/\sqrt{C_{ii}}\) and \(T=r^T C^{-1}r\) using \(C=DVD^T\) and Cholesky solves. Preserve the training–target cross terms. Use the upper chi-square tail with degrees of freedom equal to target count. This reference is exact for fixed Gaussian covariance and linear unbiased prediction, approximate for rounded percentage errors with estimated references. No further subtraction for training parameters.

Use 0.01 per test (Bonferroni family level 0.05). Call a challenge robust only if p < 0.01 throughout baseline and applicable checks 1–6. For conditional support require 0.05 ≤ p ≤ 0.99 throughout and at least 80% power throughout against the following specified departures. Otherwise report grey, including implausibly little scatter. Report power using the noncentral chi-square tail above the same 1% critical value with noncentrality \(d^T C^{-1}d\). Use these design benchmarks, without interpreting them as theory predictions.

- A and A0 use a coherent 5% upward target displacement relative to the endpoint mean on LA22 only. S0 and S1 use a 5% upward displacement of all held rows relative to the training mean at each x. All means in the benchmarks and scores are arithmetic. Five percent probes deviations exceeding a single reduced-energy scale allowance.
- P uses \(d=0.20(f_{460}-f_{575})s_{460}\), a first-order benchmark for a longitudinal fraction of one fifth.

Compare A with A0 and S1 with S0 on identical targets by the difference in mean squared errors divided pointwise by the same squared training mean (flexible minus restricted). Report both losses. Credit a conditional predictive advantage only with lower loss throughout, support for the flexible model and a robust challenge to its restriction. The loss, stratum tests and log contrast are descriptive. Keep the log contrast error on the observed relative scale to preserve exact scale cancellation. No selection by subgroup, largest pull or scenario. Check any discrepancy against locators, signs, conventions and shared processing before interpretation.

## Validation and reporting

Use production functions on synthetic grids before opening the store. Verify noiseless reproduction for each law, constant-scale cancellation, a signed covariance entry, correction exactly once, target perturbation leaving forecasts fixed and a large injected residual triggering rejection. Require agreement within \(10^{-9}\) absolute for deterministic numeric checks. Reject corrupted input and exercise the full command on a mock store. For each distinct forecast use 10,000 Gaussian draws with known fixed covariance including cross-energy terms, NumPy PCG64 seed 8003, in order A, A0, P, S0, S1. Propagate simulated row noise through D. Require absolute pooled mean pull below 0.05, pooled standard deviation within 0.05 of one and rejection fraction in [0.005,0.015]. Report bias, scatter and rejection rates. This checks linear propagation conditional on V. It cannot validate H1's nuisance model.

Record identifiers, inputs used, fits, scenarios, diagnostics and decisions in results/analysis.json and baseline target-level observations, predictions, residuals, uncertainties and locators in results/observations.tsv. Use one PDF in results/figures/test.pdf. Plot H1 LAr at \(Q^2=500\) GeV², \(x=0.0116\), the lowest transfer with printed \(y_{460}=0.850\). Show all three measurements against f with marginal one-standard-deviation bars from V, marked training and target energies, both fitted lines, distinct symbols and line styles, dimensionless axes and legend.

Conclusions concern already corrected E2 measurements with E4 dependencies and E3 fitted responses. Follow [4] in neglecting the parity-odd term through 800 GeV². A freely varying third response saturates the triplets. A discrepancy could involve that approximation, migrations or common fitted corrections. The tables cannot separate these causes. No independent quantum chromodynamic calculation, event-level re-extraction or inference of constituent identity follows here.
