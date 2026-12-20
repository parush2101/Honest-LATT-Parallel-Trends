# Fracking and county population within shale plays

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
0.2 to 1.2 when one cohort is left out. With 16 play clusters the pooled pre-trend is rejected. With the package's own population series the
placebo p of the pooled pre-trend is .048. Jobs and wages do not change story after the screen, income per head fails the pooled test.
Population was picked after seeing four outcomes here and 33 other designs.
