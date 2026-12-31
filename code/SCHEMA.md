# Individual H1 reduced cross sections

There are **65 exact pairs** of positron measurements in the original high-inelasticity sample. Its high-energy rows cover other points. A separate H1 liquid-argon analysis provides **62 exact triplets** of positron measurements. These two releases permit different tests. The full design grid at the end contains no cross sections or uncertainty values. Reference numbers refer to SOURCE-CHAIN.md.

## Files and replay

Use logical paths `spacal.tsv` and `lar.tsv` at payload root. Ten supporting PDFs live under `sources/`, named by versioned arXiv identifier followed by `.pdf`. The open store's `SEALED-RECORD.json` has a `files` array with logical `path`, relative physical `sealed_path`, `bytes` and `sha256` for each input. Verify the record against the frozen manifest and the files against their entries. The PDFs provide provenance. Downstream numeric work needs only the TSVs.

After authorised access, replay into an empty scratch directory using either an open store or a reconstructed payload with the original `sources/` hierarchy. The standalone extractor contains no measurements. No network, OCR or manual transcription is needed. The reference environment used Python 3.12.13, pypdf 6.16.1 and Poppler pdftotext 24.02.0.

```sh
PYTHONDONTWRITEBYTECODE=1 python code/extract.py INPUT SCRATCH --design SCRATCH/grid.txt
```

Both outputs use UTF-8, tabs and LF with one header row. The following headers use spaces for legibility. All numbers are decimal, with ASCII minus. Preserve the strings to recover printed precision. Parse coordinates as exact decimal numbers for joins, especially across different numbers of trailing zeroes.

```text
source table page row sample ep q2 x y sigma stat unc tot em angle had noise asym tag
source table page row sample ep q2 x y sigma stat unc tot unc_em unc_had cor em angle had noise asym disc bg scale
```

- `source` is the arXiv identifier including version, without prefix or extension. `table`, `page`, `row` are one-based integers. Page counts the PDF cover as 1. Row restarts at each physical page, skipping headers. The unique locator is `(source,page,row)`. Order follows the following table, then top to bottom on each page. Retained rows keep their original numbers.
- `ep` is proton energy in GeV. The nominal lepton energy is 27.6 GeV [1,4,5]. `q2` denotes positive momentum transfer squared in GeV². `x` is dimensionless Bjorken x. `y` is dimensionless inelasticity. Only LA26 has an empty field for y, on all 47 rows. Compute y = q2/(4 × 27.6 × ep × x) if needed. No other fields are blank.
- `sigma` is the **printed** dimensionless reduced neutral-current cross section. For `lar.tsv` use **sigma times scale**. The scale equals 1.018 for LA22 and LA26 [4,6] and 1 for LA460 and LA575. Apply it once. Use `sigma` directly for `spacal.tsv`. An overall scale multiplies absolute errors too. All tabulated error columns are relative percentages and remain unchanged.
- `stat`, `unc`, `tot` are statistical, pointwise uncorrelated systematic and total errors. Total excludes normalisation. In LAr, `cor` is the total correlated component and `unc_em`, `unc_had` are parts of `unc`. The latter two and `cor`, `tot` are bookkeeping columns when the full decomposition is used. Do not add them a second time.
- Signed percentage shifts `em angle had noise` describe the electromagnetic scale, lepton polar angle, hadronic scale and calorimeter noise. `asym` describes background charge asymmetry. `tag` is electron-tagger acceptance. `disc` is the LAr electron discriminator cut. `bg` is the nominal LAr photoproduction background subtraction at 920. Ordinary numeric zero represents an inapplicable column absent from a source. Those structural zeroes are `asym` for BST and CJC, `bg` for LA460 and LA575, and `asym disc` for LA22 and LA26. Preserve all printed signs including any signed zero. Read the source column even close to a selection boundary.
- A signed vector gives shifts for a single source across bins. Multiply each percentage by a specified cross-section reference divided by 100 for absolute units. A shared source contributes the outer product of these shifts, retaining signs. LAr captions identify positive one-standard-deviation variations. The SpaCal captions identify signed correlated effects without fully specifying the cross-sample links. See SOURCE-CHAIN.md on distinct normalisation uncertainties and correlations.

| File | Sample | Source table | PDF page | Rows read | Rows kept | ep | Beam charge |
|---|---|---|---|---:|---:|---:|---|
| spacal | BST | 1012.4355v1 T10 | 32 | 26 | 26 | 920 | symmetric e± |
| spacal | CJC | 1012.4355v1 T11 | 33 | 29 | 29 | 920 | symmetric e± |
| spacal | SP460 | 1012.4355v1 T12–13 | 34–35 | 40 + 32 | 72 | 460 | e+ |
| spacal | SP575 | 1012.4355v1 T14–15 | 36–37 | 50 + 41 | 91 | 575 | e+ |
| lar | LA460 | 1312.4821v2 T3 | 26–27 | 54 + 44 | 62 | 460 | e+ |
| lar | LA575 | 1312.4821v2 T4 | 28–29 | 53 + 65 | 62 | 575 | e+ |
| lar | LA22 | 1206.7007v1 T22 | 58 | 61 | 15 | 920 | e+ |
| lar | LA26 | 1206.7007v1 T26 | 62–63 | 62 + 76 | 47 | 920 | e+ |

## Which measurements match?

**SpaCal.** All 218 rows are present. The 150 distinct (q2,x) labels include 65 SP460–SP575 pairs, 7 SP460 alone, 26 SP575 alone and 52 labels at 920 alone. Three of the last group have both BST and CJC measurements, at (8.5, 0.00009860), (12, 0.0001392), (12, 0.0001578). These are separate running periods at one energy. There are no triplets. The paired y460 values 0.120, 0.200, 0.310, 0.490, 0.650, 0.750, 0.800, 0.850 occur 9, 9, 9, 11, 10, 8, 1, 8 times respectively. On every pair y575 = 0.8 y460 exactly as printed. Only x = 0.0001973, 0.001973 and 0.002466 have both beams at two q2 values, respectively (6.5,8.5), (12,20) and (15,25).

**LAr.** Intersect LA460 and LA575 on numeric (q2,x), then intersect these 93 pairs with the union of LA22 and LA26. Neither 920 table supplies the same matched key as the other. The 186 retained rows comprise 62 triplets with Pe corrected to zero. The 15 LA22 triplets have y460 of 0.490, 0.650, 0.750, 0.850 with counts 5, 3, 4, 3. Their printed y575 and y920 are exactly 0.8 and 0.5 times y460. The 47 LA26 triplets have y460 from 0.015 to 0.379, with little longitudinal sensitivity at the low end. Four x labels 0.05, 0.08, 0.13 and 0.18 each have all seven q2 labels 200, 250, 300, 400, 500, 650 and 800. This grid allows comparisons at fixed x across momentum transfer. No bin translations were made. Overlapping 920 source tables outside the intersection must not be pooled as independent data [5, §7.1.1].

## Printed precision

SpaCal gives one decimal for q2, three after the decimal in the scientific mantissa of x, two decimals for y at 920 and three otherwise, three decimals for sigma and two for percentage errors. LAr gives integer q2, x with three significant figures at 460/575 and four decimal places at 920, y to three decimals where present, three or four decimals for retained sigma at 460/575 and four at 920, and one decimal for percentage errors at 460/575 versus two at 920. Treat the last displayed digit as a precision limit. A nominal bin label need not be a nearest-digit rounding of an independently reconstructed coordinate.

The maximum absolute differences between printed y and q2/(4 × 27.6 × ep × x) are approximately 0.00228, 0.00493, 0.00185, 0.00197, 0.00236, 0.00189, 0.00118 for BST, CJC, SP460, SP575, LA460, LA575, LA22 respectively. Keep the two conventions distinguishable. H1 defines nominal y bins for parts of these grids [1, §4.1 and Table 4, 4, §4.4]. The equalities above use the printed labels. Matching on rounded x alone cannot prove identical underlying unrounded centres or acceptances.

## Complete design grid

The following space-separated block reproduces the optional grid output. A dash in this display stands for the empty y field in LA26.

```text
sample page row q2 x y
BST 32 1 2.5 0.00002900 0.85
BST 32 2 2.5 0.00003290 0.75
BST 32 3 2.5 0.00003790 0.65
BST 32 4 3.5 0.00004060 0.85
BST 32 5 3.5 0.00004600 0.75
BST 32 6 3.5 0.00005310 0.65
BST 32 7 3.5 0.00008000 0.43
BST 32 8 5.0 0.00005800 0.85
BST 32 9 5.0 0.00006580 0.75
BST 32 10 5.0 0.00007590 0.65
BST 32 11 5.0 0.0001300 0.38
BST 32 12 6.5 0.00007540 0.85
BST 32 13 6.5 0.00008550 0.75
BST 32 14 6.5 0.00009860 0.65
BST 32 15 6.5 0.0001300 0.49
BST 32 16 6.5 0.0002000 0.32
BST 32 17 6.5 0.0003200 0.20
BST 32 18 8.5 0.00009860 0.85
BST 32 19 8.5 0.0001118 0.75
BST 32 20 8.5 0.0001290 0.65
BST 32 21 8.5 0.0002000 0.42
BST 32 22 8.5 0.0003200 0.26
BST 32 23 12.0 0.0001392 0.85
BST 32 24 12.0 0.0001578 0.75
BST 32 25 12.0 0.0001821 0.65
BST 32 26 12.0 0.0002000 0.59
CJC 33 1 8.5 0.00009860 0.85
CJC 33 2 12.0 0.0001392 0.85
CJC 33 3 12.0 0.0001578 0.75
CJC 33 4 15.0 0.0001741 0.85
CJC 33 5 15.0 0.0001973 0.75
CJC 33 6 15.0 0.0002276 0.65
CJC 33 7 20.0 0.0002321 0.85
CJC 33 8 20.0 0.0002630 0.75
CJC 33 9 20.0 0.0003035 0.65
CJC 33 10 25.0 0.0002901 0.85
CJC 33 11 25.0 0.0003288 0.75
CJC 33 12 25.0 0.0003794 0.65
CJC 33 13 25.0 0.0005000 0.49
CJC 33 14 25.0 0.0008000 0.31
CJC 33 15 35.0 0.0004603 0.75
CJC 33 16 35.0 0.0005311 0.65
CJC 33 17 35.0 0.0008000 0.43
CJC 33 18 35.0 0.001300 0.27
CJC 33 19 35.0 0.002000 0.17
CJC 33 20 45.0 0.0006341 0.70
CJC 33 21 45.0 0.0008000 0.55
CJC 33 22 45.0 0.001300 0.34
CJC 33 23 45.0 0.002000 0.22
CJC 33 24 60.0 0.001302 0.45
CJC 33 25 60.0 0.002000 0.30
CJC 33 26 60.0 0.003200 0.18
CJC 33 27 90.0 0.002004 0.44
CJC 33 28 90.0 0.003200 0.28
CJC 33 29 90.0 0.005000 0.18
SP460 34 1 1.5 0.00003480 0.850
SP460 34 2 2.0 0.00004640 0.850
SP460 34 3 2.0 0.00005260 0.750
SP460 34 4 2.5 0.00005800 0.850
SP460 34 5 2.5 0.00006580 0.750
SP460 34 6 2.5 0.00007590 0.650
SP460 34 7 3.5 0.00008120 0.850
SP460 34 8 3.5 0.00009210 0.750
SP460 34 9 3.5 0.0001062 0.650
SP460 34 10 3.5 0.0001409 0.490
SP460 34 11 5.0 0.0001160 0.850
SP460 34 12 5.0 0.0001315 0.750
SP460 34 13 5.0 0.0001517 0.650
SP460 34 14 5.0 0.0002013 0.490
SP460 34 15 6.5 0.0001509 0.850
SP460 34 16 6.5 0.0001710 0.750
SP460 34 17 6.5 0.0001973 0.650
SP460 34 18 6.5 0.0002617 0.490
SP460 34 19 6.5 0.0004136 0.310
SP460 34 20 8.5 0.0001973 0.850
SP460 34 21 8.5 0.0002236 0.750
SP460 34 22 8.5 0.0002580 0.650
SP460 34 23 8.5 0.0003422 0.490
SP460 34 24 8.5 0.0005409 0.310
SP460 34 25 8.5 0.0008384 0.200
SP460 34 26 8.5 0.001397 0.120
SP460 34 27 12.0 0.0002785 0.850
SP460 34 28 12.0 0.0003156 0.750
SP460 34 29 12.0 0.0003642 0.650
SP460 34 30 12.0 0.0004831 0.490
SP460 34 31 12.0 0.0007636 0.310
SP460 34 32 12.0 0.001184 0.200
SP460 34 33 12.0 0.001973 0.120
SP460 34 34 15.0 0.0003481 0.850
SP460 34 35 15.0 0.0003945 0.750
SP460 34 36 15.0 0.0004552 0.650
SP460 34 37 15.0 0.0006039 0.490
SP460 34 38 15.0 0.0009545 0.310
SP460 34 39 15.0 0.001479 0.200
SP460 34 40 15.0 0.002466 0.120
SP460 35 1 20.0 0.0004642 0.850
SP460 35 2 20.0 0.0005261 0.750
SP460 35 3 20.0 0.0006070 0.650
SP460 35 4 20.0 0.0008052 0.490
SP460 35 5 20.0 0.001273 0.310
SP460 35 6 20.0 0.001973 0.200
SP460 35 7 20.0 0.003288 0.120
SP460 35 8 25.0 0.0006165 0.800
SP460 35 9 25.0 0.0007587 0.650
SP460 35 10 25.0 0.001007 0.490
SP460 35 11 25.0 0.001591 0.310
SP460 35 12 25.0 0.002466 0.200
SP460 35 13 25.0 0.004110 0.120
SP460 35 14 35.0 0.0009206 0.750
SP460 35 15 35.0 0.001062 0.650
SP460 35 16 35.0 0.001409 0.490
SP460 35 17 35.0 0.002227 0.310
SP460 35 18 35.0 0.003452 0.200
SP460 35 19 35.0 0.005754 0.120
SP460 35 20 45.0 0.001366 0.650
SP460 35 21 45.0 0.001812 0.490
SP460 35 22 45.0 0.002864 0.310
SP460 35 23 45.0 0.004439 0.200
SP460 35 24 45.0 0.007398 0.120
SP460 35 25 60.0 0.002416 0.490
SP460 35 26 60.0 0.003818 0.310
SP460 35 27 60.0 0.005918 0.200
SP460 35 28 60.0 0.009864 0.120
SP460 35 29 90.0 0.003623 0.490
SP460 35 30 90.0 0.005727 0.310
SP460 35 31 90.0 0.008877 0.200
SP460 35 32 90.0 0.01480 0.120
SP575 36 1 1.5 0.00002790 0.848
SP575 36 2 2.0 0.00003720 0.848
SP575 36 3 2.0 0.00004150 0.760
SP575 36 4 2.5 0.00004650 0.848
SP575 36 5 2.5 0.00005190 0.760
SP575 36 6 2.5 0.00005800 0.680
SP575 36 7 3.5 0.00006510 0.848
SP575 36 8 3.5 0.00007270 0.760
SP575 36 9 3.5 0.00008120 0.680
SP575 36 10 3.5 0.00009210 0.600
SP575 36 11 3.5 0.0001062 0.520
SP575 36 12 5.0 0.00009310 0.848
SP575 36 13 5.0 0.0001038 0.760
SP575 36 14 5.0 0.0001160 0.680
SP575 36 15 5.0 0.0001315 0.600
SP575 36 16 5.0 0.0001517 0.520
SP575 36 17 5.0 0.0002013 0.392
SP575 36 18 6.5 0.0001210 0.848
SP575 36 19 6.5 0.0001350 0.760
SP575 36 20 6.5 0.0001509 0.680
SP575 36 21 6.5 0.0001710 0.600
SP575 36 22 6.5 0.0001973 0.520
SP575 36 23 6.5 0.0002617 0.392
SP575 36 24 8.5 0.0001582 0.848
SP575 36 25 8.5 0.0001765 0.760
SP575 36 26 8.5 0.0001973 0.680
SP575 36 27 8.5 0.0002236 0.600
SP575 36 28 8.5 0.0002580 0.520
SP575 36 29 8.5 0.0003422 0.392
SP575 36 30 8.5 0.0005409 0.248
SP575 36 31 8.5 0.0008384 0.160
SP575 36 32 8.5 0.001397 0.096
SP575 36 33 12.0 0.0002233 0.848
SP575 36 34 12.0 0.0002492 0.760
SP575 36 35 12.0 0.0002785 0.680
SP575 36 36 12.0 0.0003156 0.600
SP575 36 37 12.0 0.0003642 0.520
SP575 36 38 12.0 0.0004831 0.392
SP575 36 39 12.0 0.0007636 0.248
SP575 36 40 12.0 0.001184 0.160
SP575 36 41 12.0 0.001973 0.096
SP575 36 42 15.0 0.0002792 0.848
SP575 36 43 15.0 0.0003115 0.760
SP575 36 44 15.0 0.0003481 0.680
SP575 36 45 15.0 0.0003945 0.600
SP575 36 46 15.0 0.0004552 0.520
SP575 36 47 15.0 0.0006039 0.392
SP575 36 48 15.0 0.0009545 0.248
SP575 36 49 15.0 0.001479 0.160
SP575 36 50 15.0 0.002466 0.096
SP575 37 1 20.0 0.0003722 0.848
SP575 37 2 20.0 0.0004153 0.760
SP575 37 3 20.0 0.0004642 0.680
SP575 37 4 20.0 0.0005261 0.600
SP575 37 5 20.0 0.0006070 0.520
SP575 37 6 20.0 0.0008052 0.392
SP575 37 7 20.0 0.001273 0.248
SP575 37 8 20.0 0.001973 0.160
SP575 37 9 20.0 0.003288 0.096
SP575 37 10 25.0 0.0004932 0.800
SP575 37 11 25.0 0.0006165 0.640
SP575 37 12 25.0 0.0007587 0.520
SP575 37 13 25.0 0.001007 0.392
SP575 37 14 25.0 0.001591 0.248
SP575 37 15 25.0 0.002466 0.160
SP575 37 16 25.0 0.004110 0.096
SP575 37 17 35.0 0.0007268 0.760
SP575 37 18 35.0 0.0008123 0.680
SP575 37 19 35.0 0.0009206 0.600
SP575 37 20 35.0 0.001062 0.520
SP575 37 21 35.0 0.001409 0.392
SP575 37 22 35.0 0.002227 0.248
SP575 37 23 35.0 0.003452 0.160
SP575 37 24 35.0 0.005754 0.096
SP575 37 25 45.0 0.001044 0.680
SP575 37 26 45.0 0.001184 0.600
SP575 37 27 45.0 0.001366 0.520
SP575 37 28 45.0 0.001812 0.392
SP575 37 29 45.0 0.002864 0.248
SP575 37 30 45.0 0.004439 0.160
SP575 37 31 45.0 0.007398 0.096
SP575 37 32 60.0 0.001578 0.600
SP575 37 33 60.0 0.001821 0.520
SP575 37 34 60.0 0.002416 0.392
SP575 37 35 60.0 0.003818 0.248
SP575 37 36 60.0 0.005918 0.160
SP575 37 37 60.0 0.009864 0.096
SP575 37 38 90.0 0.003623 0.392
SP575 37 39 90.0 0.005727 0.248
SP575 37 40 90.0 0.008877 0.160
SP575 37 41 90.0 0.01480 0.096
LA460 26 17 150 0.00800 0.369
LA460 26 18 150 0.0130 0.227
LA460 26 24 200 0.0130 0.303
LA460 26 25 200 0.0200 0.197
LA460 26 26 200 0.0320 0.123
LA460 26 27 200 0.0500 0.079
LA460 26 28 200 0.0800 0.049
LA460 26 29 200 0.130 0.030
LA460 26 30 200 0.180 0.022
LA460 26 35 250 0.0100 0.490
LA460 26 36 250 0.0130 0.379
LA460 26 37 250 0.0200 0.246
LA460 26 38 250 0.0320 0.154
LA460 26 39 250 0.0500 0.098
LA460 26 40 250 0.0800 0.062
LA460 26 41 250 0.130 0.038
LA460 26 42 250 0.180 0.027
LA460 26 47 300 0.0121 0.490
LA460 26 48 300 0.0200 0.295
LA460 26 49 300 0.0320 0.185
LA460 26 50 300 0.0500 0.118
LA460 26 51 300 0.0800 0.074
LA460 26 52 300 0.130 0.045
LA460 26 53 300 0.180 0.033
LA460 26 54 300 0.400 0.015
LA460 27 2 400 0.0105 0.750
LA460 27 3 400 0.0121 0.650
LA460 27 4 400 0.0161 0.490
LA460 27 5 400 0.0320 0.246
LA460 27 6 400 0.0500 0.157
LA460 27 7 400 0.0800 0.098
LA460 27 8 400 0.130 0.061
LA460 27 9 400 0.180 0.044
LA460 27 10 400 0.400 0.020
LA460 27 11 500 0.0116 0.850
LA460 27 12 500 0.0131 0.750
LA460 27 14 500 0.0201 0.490
LA460 27 15 500 0.0320 0.308
LA460 27 16 500 0.0500 0.197
LA460 27 17 500 0.0800 0.123
LA460 27 18 500 0.130 0.076
LA460 27 19 500 0.180 0.055
LA460 27 20 500 0.250 0.039
LA460 27 23 650 0.0151 0.850
LA460 27 24 650 0.0171 0.750
LA460 27 25 650 0.0197 0.650
LA460 27 26 650 0.0261 0.490
LA460 27 27 650 0.0500 0.256
LA460 27 28 650 0.0800 0.160
LA460 27 29 650 0.130 0.098
LA460 27 30 650 0.180 0.071
LA460 27 31 650 0.250 0.051
LA460 27 32 650 0.400 0.032
LA460 27 34 800 0.0185 0.850
LA460 27 35 800 0.0210 0.750
LA460 27 36 800 0.0242 0.650
LA460 27 38 800 0.0500 0.315
LA460 27 39 800 0.0800 0.197
LA460 27 40 800 0.130 0.121
LA460 27 41 800 0.180 0.087
LA460 27 42 800 0.250 0.063
LA460 27 43 800 0.400 0.039
LA575 28 23 150 0.00800 0.295
LA575 28 24 150 0.0130 0.182
LA575 28 32 200 0.0130 0.242
LA575 28 33 200 0.0200 0.157
LA575 28 34 200 0.0320 0.098
LA575 28 35 200 0.0500 0.063
LA575 28 36 200 0.0800 0.039
LA575 28 37 200 0.130 0.024
LA575 28 38 200 0.180 0.018
LA575 28 45 250 0.0100 0.392
LA575 28 46 250 0.0130 0.303
LA575 28 47 250 0.0200 0.197
LA575 28 48 250 0.0320 0.123
LA575 28 49 250 0.0500 0.079
LA575 28 50 250 0.0800 0.049
LA575 28 51 250 0.130 0.030
LA575 28 52 250 0.180 0.022
LA575 29 6 300 0.0121 0.392
LA575 29 7 300 0.0200 0.236
LA575 29 8 300 0.0320 0.148
LA575 29 9 300 0.0500 0.094
LA575 29 10 300 0.0800 0.059
LA575 29 11 300 0.130 0.036
LA575 29 12 300 0.180 0.026
LA575 29 13 300 0.400 0.012
LA575 29 17 400 0.0105 0.600
LA575 29 18 400 0.0121 0.520
LA575 29 19 400 0.0161 0.392
LA575 29 20 400 0.0320 0.197
LA575 29 21 400 0.0500 0.126
LA575 29 22 400 0.0800 0.079
LA575 29 23 400 0.130 0.049
LA575 29 24 400 0.180 0.035
LA575 29 25 400 0.400 0.016
LA575 29 28 500 0.0116 0.680
LA575 29 29 500 0.0131 0.600
LA575 29 31 500 0.0201 0.392
LA575 29 32 500 0.0320 0.246
LA575 29 33 500 0.0500 0.157
LA575 29 34 500 0.0800 0.098
LA575 29 35 500 0.130 0.061
LA575 29 36 500 0.180 0.044
LA575 29 37 500 0.250 0.032
LA575 29 42 650 0.0151 0.680
LA575 29 43 650 0.0171 0.600
LA575 29 44 650 0.0197 0.520
LA575 29 45 650 0.0261 0.392
LA575 29 46 650 0.0500 0.205
LA575 29 47 650 0.0800 0.128
LA575 29 48 650 0.130 0.079
LA575 29 49 650 0.180 0.057
LA575 29 50 650 0.250 0.041
LA575 29 51 650 0.400 0.026
LA575 29 55 800 0.0185 0.680
LA575 29 56 800 0.0210 0.600
LA575 29 57 800 0.0242 0.520
LA575 29 59 800 0.0500 0.252
LA575 29 60 800 0.0800 0.157
LA575 29 61 800 0.130 0.097
LA575 29 62 800 0.180 0.070
LA575 29 63 800 0.250 0.050
LA575 29 64 800 0.400 0.032
LA22 58 26 250 0.0100 0.245
LA22 58 33 300 0.0121 0.245
LA22 58 38 400 0.0105 0.375
LA22 58 39 400 0.0121 0.325
LA22 58 40 400 0.0161 0.245
LA22 58 44 500 0.0116 0.425
LA22 58 45 500 0.0131 0.375
LA22 58 47 500 0.0201 0.245
LA22 58 51 650 0.0151 0.425
LA22 58 52 650 0.0171 0.375
LA22 58 53 650 0.0197 0.325
LA22 58 54 650 0.0261 0.245
LA22 58 58 800 0.0185 0.425
LA22 58 59 800 0.0210 0.375
LA22 58 60 800 0.0242 0.325
LA26 62 5 150 0.0080 -
LA26 62 6 150 0.0130 -
LA26 62 10 200 0.0130 -
LA26 62 11 200 0.0200 -
LA26 62 12 200 0.0320 -
LA26 62 13 200 0.0500 -
LA26 62 14 200 0.0800 -
LA26 62 15 200 0.1300 -
LA26 62 16 200 0.1800 -
LA26 62 19 250 0.0130 -
LA26 62 20 250 0.0200 -
LA26 62 21 250 0.0320 -
LA26 62 22 250 0.0500 -
LA26 62 23 250 0.0800 -
LA26 62 24 250 0.1300 -
LA26 62 25 250 0.1800 -
LA26 62 29 300 0.0200 -
LA26 62 30 300 0.0320 -
LA26 62 31 300 0.0500 -
LA26 62 32 300 0.0800 -
LA26 62 33 300 0.1300 -
LA26 62 34 300 0.1800 -
LA26 62 35 300 0.4000 -
LA26 62 39 400 0.0320 -
LA26 62 40 400 0.0500 -
LA26 62 41 400 0.0800 -
LA26 62 42 400 0.1300 -
LA26 62 43 400 0.1800 -
LA26 62 44 400 0.4000 -
LA26 62 48 500 0.0320 -
LA26 62 49 500 0.0500 -
LA26 62 50 500 0.0800 -
LA26 62 51 500 0.1300 -
LA26 62 52 500 0.1800 -
LA26 62 53 500 0.2500 -
LA26 62 57 650 0.0500 -
LA26 62 58 650 0.0800 -
LA26 62 59 650 0.1300 -
LA26 62 60 650 0.1800 -
LA26 62 61 650 0.2500 -
LA26 62 62 650 0.4000 -
LA26 63 4 800 0.0500 -
LA26 63 5 800 0.0800 -
LA26 63 6 800 0.1300 -
LA26 63 7 800 0.1800 -
LA26 63 8 800 0.2500 -
LA26 63 9 800 0.4000 -
```
