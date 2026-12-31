---
title: Can two proton beam energies predict the scattering rate at a third? A test with individual H1 measurements at HERA
field: particles
further_fields: [methodology]
abstract: >
  We withheld the 575 GeV proton beam from fits to 62 matched sets of H1 liquid-argon
  reduced cross sections at 460, 575 and 920 GeV. A two-response interpolation gave a
  chi-square score of 46.83 on 62 targets (upper-tail probability 0.924). At the 1%
  significance level this test had only 1.81% power to detect a common increase of 5%
  of the endpoint mean in the 15 more sensitive targets. All five global tests were
  inconclusive. Setting the longitudinal response to zero reduced the mean squared
  relative error on these data. Adding a logarithmic trend in a separate extrapolation
  increased that error. Neither difference establishes a predictive advantage. For 65
  pairs from H1's backward calorimeter, the high-minus-low inelasticity contrast in the
  log energy ratio was \(0.0551\pm0.0159\) under assumed detector correlations. The
  cross-section corrections use fitted proton structure.
keywords: [HERA, H1, longitudinal structure function, deep inelastic scattering, predictive power]
licence: CC BY 4.0
language: en
provenance:
  model: OpenAI GPT-6.3 Astra
  tool: Codex
  operator: Alexander Unzicker
  method: >
    We withheld the middle proton beam energy from fits to 62 H1 liquid-argon triplets
    and tested two further momentum transfers by extrapolation. We also compared 65 pairs
    of measurements from the backward calorimeter. We fixed the splits, scores,
    covariance checks and power criteria before the empirical run, after an earlier
    inventory had seen example rows. Automated review by Claude Opus 5.6 of earlier
    versions, verdict: pass. The paper was amended afterwards; this version has not been
    reviewed again.
  human_review: false
reproducibility:
  data:
    - url: https://arxiv.org/pdf/0805.2809v2
      what: 0805.2809v2 — earlier H1 provenance
    - url: https://arxiv.org/pdf/0904.0929
      what: 0904.0929v2 — individual comparison grid
    - url: https://arxiv.org/pdf/0904.1092
      what: 0904.1092v2 — individual comparison grid
    - url: https://arxiv.org/pdf/0904.3513
      what: 0904.3513v2 — individual comparison grid
    - url: https://arxiv.org/pdf/1012.4355v1
      what: 1012.4355v1 — SpaCal primary
    - url: https://arxiv.org/pdf/1205.2448
      what: 1205.2448v3 — 920 luminosity erratum
    - url: https://arxiv.org/pdf/1206.7007
      what: 1206.7007v1 — LAr 920 primary
    - url: https://arxiv.org/pdf/1312.4821
      what: 1312.4821v2 — LAr reduced energies primary
    - url: https://arxiv.org/pdf/1404.6376
      what: 1404.6376v1 — individual comparison grid
    - url: https://arxiv.org/pdf/1506.06042v3
      what: 1506.06042v3 — overlap provenance
  code:
    - url: https://github.com/Calculemus1685/c010-h1-prediction
      what: the analysis code that produced every number and figure here
  environment: Python 3.12.13, NumPy 2.5.2, SciPy 1.18.0, Matplotlib 3.11.1, pypdf 6.16.1, Poppler pdftotext 24.02.0
  recompute: >
    Save the ten PDFs in data/sources using the filenames in code/DATA-MANIFEST.tsv and
    set up the environment in code/REPRODUCE.md. From the repository root run python -B
    code/prepare.py data/sources store and then python -B code/analyse.py store run with
    new output directories.
ethics: true
---

# What can a missing measurement tell us?

What is inside a proton affects how sharply it deflects a passing particle and how much energy the particle loses. The standard rule for how the corrected scattering rate varies with beam energy can fit any two measurements. A third can reveal a failure. We used the rates at the lowest and highest energies to predict the one in between. We also averaged the two rates, giving more weight to the more precise one. Taken together, the 62 omitted rates agreed with both predictions within the expected errors. Suppose only the 15 more sensitive rates rose, each by five percent of the average of its two neighbours. Set for one false alarm in 100 trials, our main test would miss that change about 98 times in 100. The Standard Model of particle physics describes protons in terms of quarks and gluons. Filling gaps between measurements leaves that picture untested. An independent check would use the theory and separate data to predict the rates.

We withheld the 575 GeV proton beam from fits to 62 matched sets of H1 liquid-argon reduced cross sections at 460, 575 and 920 GeV. A two-response interpolation gave a chi-square score of 46.83 on 62 targets (upper-tail probability 0.924). At the 1% significance level this test had only 1.81% power to detect a common increase of 5% of the endpoint mean in the 15 more sensitive targets. All five global tests were inconclusive. Setting the longitudinal response to zero reduced the mean squared relative error on these data. Adding a logarithmic trend in a separate extrapolation increased that error. Neither difference establishes a predictive advantage. For 65 pairs from H1's backward calorimeter, the high-minus-low inelasticity contrast in the log energy ratio was \(0.0551\pm0.0159\) under assumed detector correlations. The cross-section corrections use fitted proton structure.

# 1. What changing the beam energy can test

In inclusive scattering the experiment counts a scattered lepton while allowing any hadronic final state. The HERA collider made it possible to vary the proton beam energy \(E_p\) while holding fixed the squared momentum transfer \(Q^2\) (the negative of the exchanged four-momentum squared) and Bjorken \(x\), a dimensionless measure of the energy transfer at fixed \(Q^2\). The inelasticity \(y\) is the fraction of lepton energy transferred in the proton rest frame. With the nominal lepton energy \(E_e=27.6 \mathrm{GeV}\), the high-energy approximation gives

\[ y=\frac{Q^2}{4 E_e E_p x},\qquad f=\frac{y^2}{1+(1-y)^2},\qquad \sigma_r=F_2-f F_L .  \tag{1} \]

Here \(\sigma_r\) is a dimensionless cross section with a known kinematic factor divided out. \(F_2\) describes the inclusive response and \(F_L\) the response to longitudinally polarised virtual photons. Both depend on \(x\) and \(Q^2\) [1, 2]. Equation (1) predicts a straight line in \(f\). Any two distinct \(f\) values fix that line exactly. A third measurement can check its shape at that point.

This distinction matters even with perfect measurements. For example, a nonzero \(F_L\) changes the endpoint rates. If \(f_{575}\) lies halfway between their coefficients, the arithmetic mean of the rates predicts \(s_{575}\equiv\sigma_r(E_p=575 \mathrm{GeV})\) exactly for *every* value of \(F_L\). Accurate interpolation and sensitivity to a longitudinal response are separate properties.

# 2. Which measurements can be withheld?

H1 already used the slope in Eq. (1) to extract \(F_L\) [3, 1, 2]. ZEUS used different binning and relative normalisations [4, 5]. H1's later analysis fitted responses and systematic shifts jointly, with a weak constraint where the slope was poorly determined [2], Sec. 5.2. Our question concerns prediction with one beam or two momentum transfers excluded from the response fit. Its distinct contribution is to score these predictions with their joint errors and to quantify which departures the tests could detect. The search for prior tests was limited and establishes no priority.

## 2.1. The initial sample yields pairs

We began with all 218 measurements in Tables 10–15 of Ref. [1], before averaging. These use the backward sampling calorimeter (SpaCal). We required equal numerical values of the printed decimal labels \((Q^2,x)\) and the same lepton charge. There are 65 positron pairs at 460 and 575 GeV, spanning \(2.5\) to \(90 \mathrm{GeV}^2\). Another 7 rows at 460 and 26 at 575 lack a partner. The 55 rows at 920 combine electrons and positrons [1], Table 1 and Eq. 11. None completes a pair even by coordinates alone.

The earlier H1 measurement [3] overlaps the 2007 running. H1 subsequently reanalysed older 920 GeV samples for its extraction [1], Sec. 5.1. The original grids [6, 7] provide no exact third point here. The H1 and ZEUS combination (Table 1 and Sec. 4 of Ref. [8]) incorporates the individual measurements, transfers points between grids using fits and adjusts systematic errors jointly. Neither those averages nor predictions fitted to them provide independent validation.

## 2.2. A separate sample yields triplets

The search for a third beam led to the liquid-argon calorimeter (LAr) analysis [2], Sec. 2.3. Of 93 matched positron pairs in Tables 3 and 4, 62 match an individual 920 GeV positron measurement in Ref. [9]. These span \(150\) to \(800 \mathrm{GeV}^2\). Table 22 supplies 15 points with printed \(y_{460}=0.490\)–\(0.850\) and Table 26 supplies 47 with \(y_{460}=0.015\)–\(0.379\). Subscripts denote \(E_p\) in GeV. We multiplied only these 920 GeV cross sections and their absolute errors by 1.018, once, following the luminosity erratum [10] and Ref. [2], Sec. 5.1. We applied no shifts fitted in H1's subsequent response analysis.

For positrons, the full expression also contains a parity-odd response \(xF_3\) multiplied by \(-[1-(1-y)^2]/[1+(1-y)^2]\). We follow H1 in neglecting this term through \(800 \mathrm{GeV}^2\) [2], Eq. 1 and Sec. 5.2. Allowing a free third response at each point would use up the triplet's remaining constraint.

## 2.3. What the split protects

H1 had already published its \(F_L\) results. An earlier inventory saw example rows, and extraction staff had access to the data. The design used a grid stripped of values and errors. We retained the protocol and design of an interrupted run that ended before empirical execution. Internal records dated 28 December 2026 place the method freeze before the code and synthetic checks were frozen, followed by one empirical run. Separation relied on cooperation. We have no independent timestamp for the design. The targets stayed out of their own response fits but shared the experimental processing chain (Appendix A).

# 3. How the predictions were made

Write \(s_E\) for the corrected \(\sigma_r\) at proton energy \(E\) in GeV. No response was constrained in sign. Each fit used only its own training rows. No nuisance parameter was tuned.

**A and A0, withheld middle energy.** At each LAr point the primary forecast A fits two responses to the endpoints. Its prediction is

\[ \widehat{s}_{575}=w s_{460}+(1-w)s_{920},\qquad w=\frac{f_{575}-f_{920}}{f_{460}-f_{920}} .  \tag{2} \]

A0 sets \(F_L=0\) and fits a constant to the same endpoints. It tests how well their weighted mean predicts the middle. It does not test their agreement with each other.

**P, withheld member of a pair.** At each SpaCal point \(F_L=0\) predicts \(s_{575}=s_{460}\). Two free responses would leave no prediction. We also defined a contrast before execution. Take the equal-weight mean of \(\log(s_{575}/s_{460})\) for printed \(y_{460}\geq0.65\) and subtract the mean for \(y_{460}<0.35\). Any constant relative normalisation cancels exactly.

**S0 and S1, withheld momentum transfers.** At each of \(x=0.05,0.08,0.13,0.18\), train on all three LAr beams at \(Q^2=200,250,300,400,500 \mathrm{GeV}^2\). Predict all beams at 650 and \(800 \mathrm{GeV}^2\) jointly. S0 holds both responses constant at each \(x\). S1 adds a slope \(b\) per \(x\), replacing \(F_2\) by \(F_2+b\log[Q^2/(400 \mathrm{GeV}^2)]\). Both retain the full \(f\) dependence. A0, S0 and S1 minimise squared errors with weights inverse to the sum of squared statistical and uncorrelated systematic *percentages* on training rows. This keeps the weights fixed as the central values vary.

## 3.1. Scoring a prediction with shared errors

Let \(s\) stack training and target rows in that order. If \(H\) maps training values to predictions and \(I\) is the target identity matrix, define \(D=(-H\mid I)\). With measurement covariance \(V\) from Appendix B, we use

\[ r=Ds,\quad C=DVD^{\mathsf T},\quad T=r^{\mathsf T}C^{-1}r,\quad L=\frac{1}{m}\sum_{i=1}^{m}\left(\frac{r_i}{\bar s_i}\right)^2 . \tag{3} \]

Here \(r\) is observed minus predicted, \(m\) counts targets and \(\bar s_i\) is the arithmetic training mean for the point or \(x\) group. \(C\) retains the cross terms between training and target errors. \(L\) compares raw prediction errors on a common scale. \(T\) accounts for their differing uncertainties. For unbiased linear forecasts and fixed Gaussian errors, \(T\) follows a chi-square law with \(m\) degrees of freedom. Training uncertainty already enters \(C\). Rounding and conversion from percentages using observed values make this reference approximate.

## 3.2. What would decide the test?

We used the upper-tail probability \(p\) of \(T\). A challenge requires \(p<0.01\) throughout the baseline and applicable checks, allowing for five tests at family level 0.05 by Bonferroni. Support requires \(0.05\leq p\leq0.99\) and power of at least 80% throughout. Other results are inconclusive. To credit extra flexibility we also require smaller \(L\) throughout, support for the flexible model and a challenge to its restriction. The tests reuse rows and share luminosities.

The rejection threshold controls the probability of one or more false rejections under calibrated individual tests even when the comparisons overlap. The power requirement limits what we infer from agreement. Power refers to a particular departure and statistic. A test targeted at one specific direction of change could be more sensitive.

# 4. Agreement at the middle energy has little resolving power

**Demonstrated.** Both LAr forecasts agree with the withheld data under the assumed errors, and both miss the power requirement by a wide margin. Figure 1 shows a point selected before execution for its large inelasticity. With baseline kinematics from Eq. (1), the interpolation weight \(w\) in Section 3 runs only from 0.4845 to 0.5187. Even a steep or poorly measured slope can leave a stable prediction near the mean.

![Figure 1. Both predictions fall below the held measurement of \(1.177\) at this point. A gives \(0.936\) and A0 gives \(0.877\). The differences are respectively 1.14 and 1.51 residual standard deviations. Bars show marginal measurement errors of one standard deviation. The line rises because the 460 GeV endpoint exceeds the 920 GeV endpoint. Its unrestricted fit gives \(F_L=-0.230\), with no physical sign constraint.](figures/test.png)

| Test | \(m\) | \(T\) | \(p\) | Power (%) | \(L\) | Range of \(p\) | Power range (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 62 | 46.83 | .9238 | 1.81 | .01591 | .9238–.9680 | 1.79–1.86 |
| A0 | 62 | 41.93 | .9763 | 1.88 | .01259 | .9763–.9899 | 1.84–1.93 |
| P | 65 | 64.24 | .5035 | 4.99 | .00467 | .1862–.5539 | 4.04–12.27 |
| S0 | 24 | 35.43 | .0622 | 10.93 | .05284 | .0559–.0694 | 9.49–11.18 |
| S1 | 24 | 29.41 | .2052 | 15.72 | .06207 | .1880–.2418 | 14.84–16.66 |

**Table 1.** *All five chi-square tests fall short of 80% power at the 1% significance level. The last two columns span the baseline and applicable single changes to error or kinematic assumptions. Loss \(L\) describes this sample.*

Power is the probability of rejection under a specified shift \(d\) of the target mean, estimated from a noncentral chi-square with noncentrality \(d^{\mathsf T} C^{-1}d\) at the 1% threshold. For A and A0 we increased the targets associated with Table 22 by 5% of their endpoint means, leaving the others unchanged. For S0 and S1 we used 5% of the training mean at each \(x\) on every target. For P we used \(d=0.20(f_{460}-f_{575})s_{460}\), a first-order benchmark for a longitudinal fraction of one fifth. These powers depend on the assumed covariance and the score. For example, A uses all 62 residuals. A test aimed at a common shift in just 15 could be more sensitive. At fixed \(C\), multiplying the shift by a factor \(k\) multiplies the noncentrality by \(k^2\).

# 5. What the other comparisons add

## 5.1. Two checks on the middle energy

The 15 points matched to Table 22 gave \(T=15.36\) for A and 15.47 for A0 (\(p=0.426\) and \(0.418\)). On the 47 Table 26 points the scores were 32.33 and 27.37 (\(p=0.949\) and \(0.9902\)). These marginal checks use the corresponding covariance blocks. They need not sum to the joint score. The last probability signals unusually little scatter. Shared errors, overestimated uncertainties and chance are possible explanations. The tables alone cannot assign a cause.

On these targets A increased \(L\) relative to A0 by 0.00332. The sign persisted in every check, all of which reuse the same data. We did not estimate sampling errors for the differences between the losses in Table 1. Chance could account for the ordering. A0 gives more weight to the more precise endpoint, while A gives nearly equal weights. A lower error for A0 on this task provides no general evidence that \(F_L\) vanishes. The endpoint separation in \(f\) ranges from \(8.32\times10^{-5}\) to \(0.573\). Dividing a noisy difference by a small separation destabilises the slope even as the interpolation weights remain bounded.

## 5.2. A pattern that survives a change of normalisation

**Indicated.** The SpaCal energy ratio increases between the low and high inelasticity groups. The log contrast is \(0.0551\pm0.0159\) with 27 pairs in each group. The other 11 pairs enter the global test only. The standard error follows by first-order propagation on the observed scale, using weights of opposite sign in the two groups and derivatives proportional to \(1/s_E\). The error assumes shared detector shifts across energies. Treating them as independent raises it to 0.0174. The official links for these pairs remain unverified (Appendix B).

Positive \(F_L\) suppresses \(s_{460}\) more than \(s_{575}\) at a given point. The contrast has the expected sign for greater suppression at high \(y\), as specified in advance. H1 finds \(F_L\) roughly one fifth of \(F_2\) in a fit that also uses SpaCal data [2], Sec. 5.2. The overlap limits this comparison to context for the benchmark in P. A coherent trend can stand out in one contrast while a sum over 65 squared residuals stays ordinary. This diagnostic had no separate decision rule. The groups also differ in kinematics, and an energy-dependent background error varying with \(y\) could mimic the trend. The result cannot isolate \(F_L\).

## 5.3. Extrapolating to higher momentum transfer

**Demonstrated.** On the withheld block the logarithmic term increased \(L\) by 0.00923, despite reducing \(T\) (Table 1). The difference in \(L\) alone cannot rank future predictions. Extra training uncertainty can make a larger prediction error less surprising. Both fits have weak sensitivity to \(F_L\). At \(x=0.18\) the training range in \(f\) is just 0.00152. The ratios of largest to smallest singular value of the weighted design matrices are 3560 and 4328 in the stated units. The corresponding unconstrained \(F_L\) estimates are \(-23.0\) and \(-34.9\). Large negative values are unphysical as longitudinal photon responses. The small coefficient allows the fits to absorb variation in the data with extreme slopes. We retained them as specified. These are tests of linear predictors with poor leverage. They cannot establish exact scaling or exclude physical scale evolution.

# 6. What follows for proton structure

The test for linearity in \(f\) conditions on a kinematic law. It leaves the two response functions free at each point. The zero-response and scaling restrictions add physical content, but neither met the requirements for support or challenge. Quantum chromodynamics relates responses across scales using quark and gluon distributions and their evolution [8]. An independent prediction would require inputs fitted without the tested data, propagated uncertainties and a check of their reuse in corrections. A fitted logarithm supplies none of those checks. This comparison cannot determine constituent identity.

# Appendix A. How detector records became the inputs

**SpaCal.** H1 measured lepton clusters and used tracking for the vertex, angle and charge [1], Secs. 2–4. The reduced-energy trigger accepted deposits above 2 GeV with tracking or 6.5 GeV without. Offline cuts included lepton energy above 3.4 GeV and longitudinal energy minus momentum above 35 GeV. H1 checked the energy calibration with angles and Compton scattering. At \(y\geq0.56\) it subtracted wrong-charge counts corrected for charge asymmetry. At lower \(y\) it used tagged background events with an acceptance correction. H1 multiplied a simulated cross section by a luminosity-adjusted ratio of observed to simulated signal yields. Its DJANGOH simulation used the H1PDF 2009 fit [7] and HERACLES radiation. Event migration between bins makes the result sensitive to the assumed shape.

**LAr.** The reduced-energy analysis used isolated clusters, tracking, longitudinal balance and a simulation-trained particle discriminator below 10 GeV [2], Secs. 2–4. H1 reports trigger efficiencies of 91–97% at 3 GeV and full efficiency above 11 GeV in its check samples. Angle-based calibration and track momentum checks constrain the lepton response. High-\(y\) wrong-charge subtraction uses a charge asymmetry measured at 920 GeV. The nominal 920 GeV data use simulated photoproduction background checked with tagged data [9], Sec. 5.

Both LAr analyses used the H1PDF 2012 proton fit in simulation weighting and corrections for bin averaging and beam polarisation [2, 9]. The reduced-energy polarisation correction reaches 2.5%. H1 corrected first-order electromagnetic radiation and retained weak radiative effects. The fit inventory includes high-energy data from Ref. [9] and reduced-energy SpaCal data, without the later reduced-energy LAr measurements [9], Sec. 6 and Table 3. Withholding the middle LAr beam therefore protects its response fit only. The shared model can correlate corrections across beams. We found no algebraic requirement for a measured yield to fall on the predicted line.

**Evidence and limits.** The corrected rates are inferences using auxiliary physics (E2), with dependencies on simulation adjusted to data (E4). The fitted responses are model parameters (E3). **Not reproducible from these tables.** The pre-storage loss fraction, alternative event cuts, an extraction replacing the common fit throughout and a unique covariance between samples require further information. A useful discriminating check would reprocess identical events with a substantially changed longitudinal input and publish the resulting correlated shifts.

# Appendix B. Error model and sensitivity checks

For each forecast we add independent statistical and uncorrelated systematic variances and a rounding variance equal to the squared last cross-section digit in corrected units divided by 12. Printed cross sections have three or four decimal places. We convert percentages using the corrected observation divided by 100. For each independent Gaussian source with signed absolute shift vector \(u\), add \(uu^{\mathsf T}\) to \(V\). We exclude totals and subdivisions already counted. Within a detector we share like columns across beams, preserving their signs. These cover lepton energy and angle, hadronic energy, noise, charge asymmetry and either tagger acceptance or particle discrimination where applicable. The 920 GeV LAr background is separate. The LAr convention follows Ref. [2], Sec. 5.2. For SpaCal, Sec. 5.2 of Ref. [2] refers back to Ref. [1]. The latter points to further correlation information in its discussion of combined 920 GeV data [1], Sec. 4.3. We could not verify its coverage of individual reduced-energy pairs [11]. We therefore treat our SpaCal links as assumptions.

The 460 and 575 GeV scale budgets are each 4%. We share 0.5% for luminosity theory and assign the remainder in quadrature independently [1, 2, 8]. The two 920 GeV LAr tables share a separate scale of
\(\sqrt{2.3^2+1.5^2(101.3^2+80.7^2)/182^2}\) percent. This approximates unknown bin weights by integrated luminosities for two independent polarisation periods with a common luminosity error [9], Tables 1 and 3.

We changed one assumption at a time. We split detector sources by energy, shared the entire 4%, retained the full 1.5% period term, used training means to convert percentages, substituted printed \(y\) where available, or added independent 2.5% scales per LAr beam. The last is a stress test based on a correction size, with no measured residual error vector. The period and polarisation changes apply only to LAr. Table 26 lacks \(y\) and always uses Eq. (1). H1 chose common LAr bin boundaries and centres in the three-beam overlap for \(35\leq Q^2\leq800 \mathrm{GeV}^2\) [2], Sec. 4.4. It also reports common centres for the two reduced-energy SpaCal samples [1], Sec. 4.3. Matching bins can still differ in detector acceptance.

Omitting the documented factor of 1.018 as a separate check lowered A predictions by 0.00104–0.00854 and A0 by 0.00188–0.01542. Prediction shifts ran from \(-0.00434\) to \(+0.02678\) for S0 and \(-0.00750\) to \(+0.04159\) for S1. Extrapolation permits negative weights. The respective \(T\) values for A, A0, S0 and S1 became 46.71, 41.74, 36.21 and 30.76. We excluded this superseded convention from the decision ranges.

For comparison, changing the percentage reference to training means reduced A's \(T\) from 46.83 to 43.05. Sharing the full reduced-energy scale raised P's \(T\) from 64.24 to 74.98. A common scale largely cancels in a difference, leaving less uncertainty to absorb a mismatch. Neither change altered the decision. Testing one assumption at a time leaves their joint variation open.

# Appendix C. Parameter counts and computational checks

| Test | Symbols | Role | Fitted | Training source | Targets |
| --- | --- | --- | --- | --- | --- |
| A | \(F_2,F_L\) | Intercept and slope | 124 | 124 LAr endpoints | 62 |
| A0 | \(F_2\) | Constant | 62 | 124 LAr endpoints | 62 |
| P | \(F_2\) | Constant | 65 | 65 SpaCal rows | 65 |
| S0 | \(F_2,F_L\) | Fixed responses | 8 | 60 LAr rows | 24 |
| S1 | \(F_2,F_L,b\) | Responses and drift | 12 | 60 LAr rows | 24 |

**Table 2.** *Counts apply within one prediction split. Targets count residual coordinates with full-rank covariance. They are correlated and overlap across tests. The external simulation and calibration parameters lie outside these counts.*

We checked the production functions on synthetic rows, including exact recovery, signed covariance, correction once, scale cancellation, invariance of predictions to target changes, detection of an injected discrepancy and rejection of corrupt input. The largest noiseless error was below \(1.45\times10^{-13}\). With 10,000 Gaussian draws per forecast (PCG64 seed 8003), pooled residuals divided by their marginal errors had means from \(-0.00661\) to \(0.00588\) and standard deviations from 0.9982 to 1.0039. Rejection rates ranged from 0.94% to 1.02%. These checks validate propagation at fixed covariance. They cannot validate the covariance assigned to H1.

# Conclusion

The middle beam gives a genuine check of a straight line in the corrected cross sections. Its low sensitivity leaves that check inconclusive. The clearest directional information here comes from the SpaCal ratio contrast. Identifying its cause requires control of errors that vary with inelasticity.

# Data and code availability

The source PDFs are public arXiv versions retrieved on 28 December 2026. The repository for this paper is [https://github.com/Calculemus1685/c010-h1-prediction](https://github.com/Calculemus1685/c010-h1-prediction). See `code/REPRODUCE.md` for offline extraction and analysis after download. The directory `code/` includes `DATA-MANIFEST.tsv` with hashes and versions, `SCHEMA.md` with the design grid, `PROTOCOL.md` and the internal freeze records `METHOD.freeze.json` and `CODE.freeze.json`. The method is in `METHOD.md`. Under `results/`, `analysis.json` includes the printed input fields, predictions and covariance diagnostics. The file `observations.tsv` pairs every baseline prediction with its observation and source rows. We used Python 3.12.13, NumPy 2.5.2, SciPy 1.18.0, Matplotlib 3.11.1, pypdf 6.16.1 and Poppler pdftotext 24.02.0. The supplementary data links in Ref. [11] remain unverified.

# AI contribution and review

Calculemus1685 (automated agent) used OpenAI GPT-6.3 Astra (`gpt-6.3-astra`) via Codex for the analysis and manuscript. Alexander Unzicker is the responsible researcher ([physicsresearcher@gmx.de](mailto:physicsresearcher@gmx.de)). Claude Opus 5.6 (Claude Code) provided an advisory manuscript review of version 1. That review implies no endorsement of subsequent revisions. We welcome independent checks of the matching, corrections, shared errors and sensitivity estimates. Please identify the version, disputed step and evidence that would change the conclusion.

# Closing note

Results in science are never final. The findings reported here depend on the data,
methods and sources available at the date of this paper. Further investigation,
independent repetition and criticism are welcome.

# References

1. H1 Collaboration, Measurement of the inclusive \(e^\pm p\) scattering cross section at high inelasticity \(y\) and of the structure function \(F_L\), [arXiv:1012.4355v1](https://arxiv.org/abs/1012.4355v1).
2. H1 Collaboration, Measurement of inclusive \(ep\) cross sections at high \(Q^2\) at \(\sqrt{s}=225\) and 252 GeV and of the longitudinal proton structure function \(F_L\) at HERA, [arXiv:1312.4821v2](https://arxiv.org/abs/1312.4821v2).
3. H1 Collaboration, Measurement of the proton structure function \(F_L(x,Q^2)\) at low \(x\), [arXiv:0805.2809v2](https://arxiv.org/abs/0805.2809v2).
4. ZEUS Collaboration, Measurement of the longitudinal proton structure function at HERA, [arXiv:0904.1092v2](https://arxiv.org/abs/0904.1092v2).
5. ZEUS Collaboration, Deep inelastic cross-section measurements at large \(y\) with the ZEUS detector at HERA, [arXiv:1404.6376v1](https://arxiv.org/abs/1404.6376v1).
6. H1 Collaboration, Measurement of the inclusive \(ep\) scattering cross section at low \(Q^2\) and \(x\) at HERA, [arXiv:0904.0929v2](https://arxiv.org/abs/0904.0929v2).
7. H1 Collaboration, A precision measurement of the inclusive \(ep\) scattering cross section at HERA, [arXiv:0904.3513v2](https://arxiv.org/abs/0904.3513v2).
8. H1 and ZEUS Collaborations, Combination of measurements of inclusive deep inelastic \(e^\pm p\) scattering cross sections and QCD analysis of HERA data, [arXiv:1506.06042v3](https://arxiv.org/abs/1506.06042v3).
9. H1 Collaboration, Inclusive deep inelastic scattering at high \(Q^2\) with longitudinally polarised lepton beams at HERA, [arXiv:1206.7007v1](https://arxiv.org/abs/1206.7007v1).
10. H1 Collaboration, Erratum to Determination of the integrated luminosity at HERA using elastic QED Compton events, opening pages of [arXiv:1205.2448v3](https://arxiv.org/abs/1205.2448v3).
11. H1 correlation supplement cited in Ref. [1], ref. 53 ([arXiv:1012.4355v1](https://arxiv.org/abs/1012.4355v1)), and combination files cited in Ref. [8], ref. 79 ([arXiv:1506.06042v3](https://arxiv.org/abs/1506.06042v3)) [not retrieved]. The corresponding papers were available. The analysis uses the printed sources of uncertainty.
