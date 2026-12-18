# Full simulation results (18 December 2026)

Main interval: hybrid, error share beta = 0.5%. True effect is 1 for every cohort. Nominal coverage 95%.
Raw output is in `out/`. Coverage is conditional on at least one cohort being kept.

## Checks before the runs
- The truncation set matched brute force on 3.8 million grid points, including draws where it splits into several pieces.
- Pilot numbers were reproduced. Part 4's true covariance matches the simulated spread (ratios .991 to 1.005 with 10 or more units per cohort).
- The two-point Rambachan-Roth check agrees with the full interval in 99% of 400 draws (the rest is grid rounding).

## Parts 1 and 2: cohort trends that cancel in the pooled study
12 cohorts: 6 flat, 3 trending up, 3 trending down by .10 a period. Cutoff .25, covariance known. 50,000 draws (Rambachan-Roth: 1,000 for coverage, 100 for length).
- **Stops**: the three downward trends end at treatment.
- **Stops + hidden**: in addition the flat cohorts are off by .10 after treatment, which no pre-trend shows.
- The pooled pre-trend test passes 95% of the time in every case. ATT bias is .062 (stops) and .112 (stops + hidden).

Coverage (%) and median length. Hybrid uses M = .10, the true size of the hidden violation.

| SE of one cohort coefficient | Pooled conventional: stops / hidden | Pooled RR, Mbar=1: stops / hidden | RR length | LATT hybrid: stops / hidden | Hybrid length |
|---|---|---|---|---|---|
| .03 | 0.0 / 0.0 | 63.4 / 0.5 | .127 | 100 / 97.8 | .235 |
| .05 | 0.0 / 0.0 | 99.6 / 46.6 | .214 | 100 / 97.7 | .259 |
| .10 | 15.0 / 0.0 | 100 / 99.9 | .427 | 100 / 97.0 | .317 |
| .15 | 48.3 / 4.9 | 100 / 100 | .641 | 99.6 / 97.0 | .435 |

Limits:
- RR bounds fail only when estimates are precise. With noisy estimates they cover and are wider.
- The hybrid depends on M. With M = 0 its coverage in stops + hidden is 0.0, 0.0, 12.5 and 59.1% down the rows. With M = .25 it covers at least 99.9%, but at SE .10 its length is .617, longer than RR's .427.
- When trends persist the pooled ATT is right (95% coverage). The LATT with M = 0 then covers 95.4, 95.0, 90.9 and 91.3%, since noise lets some trending cohorts through.
- RR targets the ATT and the hybrid targets the LATT. They are equal here only because the effect is the same in every cohort.

## Part 3: cohorts near the cutoff
8 cohorts, cutoff .40, SE .16, M = 0, covariance known, 100,000 draws. "Near" cohorts have a pre-trend of .36.
Correlation between a pre coefficient and the effect is governed by rho. Entries are coverage, median length, 90th percentile length.

| rho | Near | Conventional | Conditional (current) | Hybrid | Split |
|---|---|---|---|---|---|
| .50 | 0 | 95.3 / .314 / .362 | 95.0 / .316 / .444 | 95.5 / .323 / .432 | 95.0 / .512 / .627 |
| .50 | 4 | 95.0 / .362 / .444 | 95.2 / .444 / .957 | 95.6 / .453 / .538 | 94.9 / .627 / .887 |
| .50 | 8 | 92.9 / .444 / .627 | 95.0 / .679 / 2.409 | 95.5 / .560 / .881 | 95.2 / .627 / .887 |
| .85 | 0 | 96.0 / .314 / .362 | 94.9 / .352 / .633 | 95.4 / .359 / .466 | 95.0 / .512 / .627 |
| .85 | 4 | 93.1 / .314 / .444 | 95.0 / .532 / 2.021 | 95.5 / .457 / .562 | 94.8 / .512 / .627 |
| .85 | 8 | 81.1 / .362 / .444 | 95.0 / .850 / 3.989 | 95.4 / .472 / .658 | 95.1 / .512 / .887 |

(2 and 6 near the cutoff, and the simultaneous interval with 99.2 to 99.9% coverage, are in `out/part3.csv`.)
- Ignoring selection is harmless with few cohorts near the cutoff and serious with many, if rho is high.
- The hybrid has a shorter median than splitting in all ten designs. The current interval's median is slightly shorter than the hybrid's when few cohorts are near, but its long tail is much worse when many are.

## Part 4: unit-level data, covariance estimated in every draw
16 periods, 8 adoption dates, n units per cohort, one never-treated group of 10n or 2n units, serially correlated errors (.5), normal or skewed, unit effects that vary. M = 0. 6,000 draws per design (simulation error of coverage about .3 points).
Ranges run over error types, control-group sizes and both designs (near the cutoff, clear-cut).

| Units per cohort | Conventional | Conditional (current) | Hybrid | Split |
|---|---|---|---|---|
| 4 | 90.7 to 93.1 | 93.7 to 94.4 | 94.3 to 94.8 | 87.4 to 90.3 |
| 6 | 91.4 to 94.6 | 94.1 to 95.5 | 94.5 to 95.9 | 91.1 to 92.4 |
| 10 | 92.1 to 95.2 | 94.4 to 95.5 | 94.9 to 95.9 | 93.1 to 93.9 |
| 20 | 92.3 to 95.2 | 94.5 to 95.5 | 95.1 to 96.0 | 94.0 to 94.9 |
| 50 | 91.8 to 95.4 | 94.6 to 95.6 | 95.0 to 95.9 | 94.0 to 95.0 |
| 200 | 92.5 to 95.5 | 95.0 to 95.3 | 95.4 to 95.8 | 94.8 to 95.0 |

- For n = 4 and 6, skewed errors were run only with the small control group near the cutoff.
- Near the cutoff the hybrid's median length is .33 to .37, against .35 to .40 for splitting and .38 to .53 for the current interval. The 90th percentiles are .43 to .56, .52 to .59 and 1.33 to 2.44.
- Estimating the covariance costs the hybrid at most 1.4 points of coverage, at n = 4.

Limits:
- No clear break for the hybrid was found. Its lowest coverage is 94.3% at n = 4. Two things help: it starts slightly above 95%, and averaging several cohorts averages out errors in the estimated variances. A study keeping only one or two tiny cohorts could do worse. That case was not isolated.
- Part 4 sets M = 0 and has no violations among kept cohorts beyond the pre-trend. Units are independent of each other, so it says nothing about a handful of clusters.
