pass

# Referee report

**Manuscript:** "Can two proton beam energies predict the scattering rate at a third? A test with individual H1 measurements at HERA", T010, Version 1, 29 December 2026 (8 pages, 1 figure, 2 tables).

**Decisive reason:** The principal claim is bounded: the middle beam agrees with the interpolation, but the test is too weak to count as support. I rebuilt the matching, covariance, predictions and scores from the public H1 tables, and every entry of Table 1 reproduced. I found no material error. The low-power conclusion also holds for a more sensitive statistic than the one the authors used.

## What was inspected

- **Local files:** `draft.pdf` (all pages, Figure 1, Tables 1 and 2) and `REVIEW-CRITERIA.md`.
- **Papers downloaded from arXiv and read in the relevant parts:** 1012.4355v1 (Ref. 1), 1312.4821v2 (Ref. 2), 1206.7007v1 (Ref. 9), 1205.2448v3 (Ref. 10). In 1506.06042v3 (Ref. 8) I only searched the text for the combination procedure and data-set list.
- **Identifiers:** the arXiv abstract pages of all ten cited papers. Titles match, and the cited versions exist. I did not read the text of Refs. 3 to 7.
- **Prior work:** one web search for an earlier held-out-beam or linearity test. None appeared in the result list. This is not evidence that none exists.
- **Access limits:** I had no access to the authors' code, archive, protocol or result files.
- **Prior involvement:** none known to me. No part of the manuscript was uploaded.

## Claim, evidence and counterargument

**Principal claim.** A straight line in f through the 460 and 920 GeV points predicts the 62 withheld 575 GeV cross sections within the assumed errors, but the test has so little power that the result is inconclusive.

**What could overturn it.** A recomputed T in the rejection region, or a materially higher power for the stated 5% shift. Neither occurred.

**Levels of evidence.** The manuscript separates detector records, model-corrected cross sections and fitted responses (Appendix A). The step that carries the conclusion is the covariance V, because it sets both T and the power.

**Strongest supporting evidence.** The independent recomputation below.

**Strongest counterargument.** The low power belongs partly to the chosen statistic. A 62-term chi-square spreads a coherent shift over many degrees of freedom. I therefore computed the best linear test aimed exactly at the stated 5% shift. Its two-sided power at the 1% level is 14.7% for A and 15.9% for A0. That is about eight times higher, yet far below the 80% requirement. "Inconclusive" survives, and Section 3.2 already warns that a directed test could be more sensitive.

**Dependence on assumed physics.** The corrected cross sections use H1PDF 2012 for simulation weighting, bin-centre and polarisation corrections. That fit includes the 920 GeV LAr data and the reduced-energy SpaCal data. The inputs are therefore not fully independent of a fitted proton model. The manuscript says so in the abstract and Appendix A. This limits the interpretation but does not force the withheld points onto the line.

## Numerical checks

I parsed the printed tables and built V as Appendix B describes.

| Quantity | Manuscript | My value |
|---|---|---|
| SpaCal rows; pairs; unpaired at 460 / 575 GeV | 218; 65; 7 / 26 | same |
| LAr pairs; triplets; Table 22 / Table 26 split | 93; 62; 15 / 47 | same |
| Range of w; range of endpoint separation in f | 0.4845–0.5187; 8.32×10⁻⁵–0.573 | same |
| A: T, p, power, L | 46.83, .9238, 1.81%, .01591 | same |
| A0: T, p, power, L | 41.93, .9763, 1.88%, .01259 | same |
| P: T, p, power, L | 64.24, .5035, 4.99%, .00467 | same |
| S0: T, p, power, L | 35.43, .0622, 10.93%, .05284 | same |
| S1: T, p, power, L | 29.41, .2052, 15.72%, .06207 | same |
| Ranges of p and power in Table 1 | as printed | same |
| Subset scores, 15 points (A, A0) | 15.36, 15.47 | same |
| Subset scores, 47 points (A, A0) | 32.33, 27.37 | same |
| SpaCal contrast; error with split sources | 0.0551 ± 0.0159; 0.0174 | same |
| T without the 1.018 factor (A, A0, S0, S1) | 46.71, 41.74, 36.21, 30.76 | same |
| Prediction shifts without the 1.018 factor | as printed | same |
| Condition numbers and F_L at x = 0.18 | 3560, 4328; −23.0, −34.9 | same |
| Figure 1: predictions, pulls, slope | 0.936, 0.877; 1.14, 1.51; −0.230 | same |

**Source checks**

- The 1.018 factor is applied in the right direction, to the right data, once. Ref. 10 says the affected cross sections "are to be scaled up by 1.8%", and Ref. 2 applies 1.018 to Tables 22 and 26 of Ref. 9.
- Ref. 2, Sec. 5.2 supports the neglect of xF₃ up to 800 GeV², the sharing of LAr systematic errors across beams, and the extra constraint at low y.
- The 4% scales, the 0.5% theory part, the 2.3% and 1.5% terms and the luminosities 101.3 and 80.7 pb⁻¹ match the cited tables and sections.
- The SpaCal selection, trigger and background descriptions match Ref. 1. The LAr trigger and background descriptions match Refs. 2 and 9.

**Additional tests of my own**

- **Contrast cuts:** With the high-y threshold at 0.55, 0.65 or 0.75 and the low-y threshold at 0.15, 0.35 or 0.50, the contrast stays between 0.052 and 0.071, at 2.9 to 3.5 standard errors. With only y ≥ 0.85 it falls to about 2 standard errors on 8 pairs. The sign does not depend on the authors' cuts.
- **920 GeV background:** Linking it to the charge-asymmetry source, with either sign, leaves T for A and A0 unchanged to two decimals.

## Issues

**Necessary corrections:** none.

**Residual concerns**

| ID | Section, page or figure | Criterion | Severity | Evidence or calculation | Effect on conclusion | Smallest adequate correction or test |
|---|---|---|---|---|---|---|
| R1 | Abstract; Secs. 5.1, 5.3 | 5, 7 | Minor | The L differences (A minus A0 = 0.00332; S1 minus S0 = 0.00923) have no uncertainty. My simulations with the authors' V give standard deviations of about 0.003–0.004 and 0.009. Both differences are about one standard deviation. | None on the global verdicts. A reader of the abstract could take the ranking of models as established. | Add one sentence giving the sampling spread, or saying the differences are within noise. |
| R2 | Abstract; plain summary; Table 1 | 5, 7 | Minor | 1.81% power is close to the 1% false-alarm rate. The abstract gives no significance level, and does not say that the figure is specific to the chi-square score. A directed test reaches about 15%. | The conclusion is unchanged and is in fact strengthened. | State the 1% level beside the power, and quote the directed-test value in Sec. 4. |
| R3 | Sec. 2.3 | 3 | Minor | The order of protocol, code and empirical run rests on the authors' account. Example rows had been seen, and H1's own F_L results were public. The manuscript discloses the first two points. | Limits the word "predefined". The main result is a null of low power, so selection has little to gain. | Release the dated protocol with the archive. |
| R4 | Sec. 5.2; Appendix B | 4, 5 | Minor | The contrast error relies on assumed links between SpaCal sources. H1's correlation supplement was not retrieved. Splitting sources by energy still leaves 3.2 standard errors. | The label "Indicated" remains fair. | Compare with the H1 supplement when it is available. |

**Optional improvements**

| ID | Section, page or figure | Criterion | Severity | Evidence or calculation | Effect on conclusion | Smallest adequate correction or test |
|---|---|---|---|---|---|---|
| O1 | Sec. 4 | 5 | Optional | The chi-square score has 7% power at a 10% shift, 68% at 20% and 95% at 25%. | Would show what the test can exclude. | Give the shift at which power reaches 80%. |
| O2 | Sec. 5.2 | 6 | Optional | F_L = 0.2 F₂ gives an expected contrast of about 0.045, consistent with 0.0551 ± 0.0159. Ref. 2 reports F_L of roughly 20% of F₂. | Places the contrast in context. It is not an independent confirmation. | Add one sentence with this comparison. |
| O3 | Sec. 4 | 6 | Optional | The quoted range of w holds for Eq. (1) kinematics. With printed y values its upper end rises to 0.559. | None. T changes only from 46.83 to 46.80. | Say that the range is for the baseline. |
| O4 | Appendix B | 6 | Optional | "Decimal equality cannot guarantee identical … bin centres" is more cautious than needed. Ref. 2, Sec. 4.4 says LAr bin boundaries and centres were chosen to be the same in the overlap region. | Slightly favours the authors. | Cite that statement. |

## Scope and presentation

- The title question gets a proportionate answer. The manuscript does not present agreement as confirmation of the two-response form, and does not read the lower error of A0 as evidence that F_L vanishes.
- The five global tests are correctly labelled inconclusive under the stated rule. The SpaCal contrast is kept apart as a diagnostic without a decision rule.
- The unphysical F_L values in the S0 and S1 fits are reported openly.
- The limitations, AI contribution and data availability statements are clear. The archive is not public, but the tables and Appendix B were sufficient for me to repeat the decisive calculations.

## Checks I could not perform

- Running the authors' code, or checking file hashes, the archive or the software environment.
- The synthetic checks in Appendix C, including the 10,000-draw rejection rates.
- The timing of the protocol, and what the extraction staff had seen.
- The H1 correlation supplement and the combination files (Ref. 11).
- Any effect that requires event-level H1 data, such as reprocessing with a changed longitudinal input.
- An exhaustive search for earlier tests of the same kind.

This report is a manuscript review with an independent recalculation from published tables. It does not replace the separate technical audit.

## What would change the verdict

- An official H1 covariance that moved T for A into the rejection region, or raised the power for the 5% shift above 80%.
- Evidence that the tests, cuts or decision rule were chosen after the results were seen.
- A revised text that presented the agreement as support for the two-response form, or the SpaCal contrast as an isolated measurement of F_L.

fa0acd86d889b16cdc9f04b606860b3f42c25c36432111a68fea8abbdf8dca71
