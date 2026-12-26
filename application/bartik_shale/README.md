# Fracking and county population within shale plays

> **Correction, 2026-12-22.** The standard errors below this box used variation across treated counties only and left out sampling noise
> in the comparison-county means. `bk_ctrl.py` adds it. Point estimates do not change. The paper uses the corrected numbers.
> The placebo results below are replaced by a randomization check that reshuffles treated status within plays (`bk_perm.py`, 5,000 draws).
>
> | | Population | House prices |
> |---|---|---|
> | ATT | 1.70 (0.40, was 0.36) | 2.83 (0.90, was 0.50) |
> | LATT, c = 3 | 0.74 (0.32, was 0.29) | 2.45 (0.68, was 0.61) |
> | ATT minus LATT | 0.96 (0.34) | 0.38 (0.80) |
> | Adjusted interval, M = 0 | [0.11, 1.37] | [0.80, 3.80] |
> | Adjusted interval, M = 3 | [-2.89, 4.37] | [-2.20, 6.80] |
> | Pooled pre-trend, Wald p (randomization p) | .047 (.058) | .030 (.054) |
> | Spread of cohort pre-trends, randomization p | .0008 | .070 |
>
> The interval for ATT minus LATT adjusts for the selection (`bk_gap.py`, `gap_intervals.json`, added 2026-12-25). At c = 3 it is
> [-0.36, 1.53] for population and [-1.25, 1.96] for house prices. Both include zero.
>
> Cohort coefficients and their covariance matrix are in `cohort_coefficients.csv` and `cohort_covariance.csv` (rows are ordered cohort:event time).
> `betahat.csv` and `sigma.csv` hold the pooled event study. `bk_checks.py` has the interval valid for any choice of cohorts, coverage given the
> kept set, and the pooled trend corrections. `bk_spatial.py` has the spatial standard errors and the play-level screen.
>
> Files: `bk_paper.py` (numbers, figure), `bk_table.py` (robustness table), `bk_other.py` (other outcomes), `run_honestdid.R`.

Data: Bartik, Currie, Greenstone and Knittel replication package (openICPSR 231454) for treatment, BEA CAINC4 for population.
Treated: the top-quartile counties of each play (112 counties in 8 usable cohorts). Comparison: the other counties of the same play.
Event year: the play's first fracking year. Base -1, pre -5 to -2, post 0 to 4, county clusters, 100 x log population.

| | Estimate |
|---|---|
| ATT | +1.70 (0.36), pooled pre-trend p .16 (placebo p .09) |
| Cohort pre-trends | spread 2.4 against a placebo median of 0.7, placebo p < .005 |
| LATT, c = 1, 2, 3 | +0.86 (0.36), +0.68 (0.30), +0.74 (0.29), keeping 2, 4 and 5 of 8 cohorts |
| ATT minus LATT, c = 3 | +0.96 (0.30), no placebo gap as large in 2,000 draws |
| Adjusted interval, M = 0 | c=1 [+0.13,+2.04], c=2 [-0.28,+1.27], c=3 [+0.16,+1.31] |
| Adjusted interval, M = c | includes zero: c=1 [-0.87,+3.04], c=3 [-2.84,+4.31] |
| ATT net of each cohort's own linear trend | +0.93 |

Why they differ: Niobrara (2010) and Barnett (2001) counties were already growing. Continuing those trends predicts +6.8 and +5.3,
and the estimated effects are +5.8 and +4.0.

Weak points: the gap falls to 0.36 (0.32) without the 2010 cohort and to 0.35 (0.34) with play-by-state comparisons. The LATT ranges from
0.3 to 1.3 when one cohort is left out. With 16 play clusters the pooled pre-trend is rejected. With the package's own population series the
placebo p of the pooled pre-trend is .048. Jobs and wages do not change story after the screen, income per head fails the pooled test.
Population was picked after seeing four outcomes here and 33 other designs.

## House prices with the same design (2026-12-21)

FHFA county index (as in the paper), 70 treated counties in 6 cohorts with data, county clusters.

| | Estimate |
|---|---|
| ATT | +2.83 (0.50), pooled pre-trend p .15 (placebo p .03) |
| Cohort pre-trends | spread placebo p .006, driven by Niobrara 2010 (+14 at -5) and two small falling cohorts |
| LATT, c = 2, 3 | +2.32 (0.59), +2.45 (0.61) |
| ATT minus LATT, c = 3 | +0.38 (0.34) |
| Adjusted interval, c = 3, M = 0 and M = c | [+1.17,+3.66] and [-1.83,+6.66] |

The screen does not change the answer here. With state clusters the M = 0 interval includes zero. Play-by-state comparisons give 3.1 and 3.0.
Tract house prices cover only 4 cohorts and the pooled pre-trend is rejected (d46).
Within plays, fracking raises house prices by about 2.5 percent. This conflicts with the paper's current reading of the state-level shale result
(effect near zero among kept cohorts).
