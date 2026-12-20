# Irrigation and population in Spain: rules fixed before any estimate was computed (2026-12-20)

Source: Cazcarro, Martin-Retortillo, Rodriguez-Lopez, Serrano and Silvestre (JEEM), Mendeley jjvy8r7m6t, file data/analysis_1910.dta.
Seen so far: cohort sizes, the code, and the abstract (positive effect only for projects begun 1950-1960). No estimate or pre-trend.

- Unit: municipality, census decades 1910-2010. Treatment g: first census with irrigated land (yexp2), as in the paper. Municipalities that switch on and off are dropped, as in the paper.
- Outcome: 100 x log population. Comparison: never-irrigated municipalities. Base: the census before g. Cohort effects weighted by cohort size.
- Pre-trend: 4, 3 and 2 censuses before g. Post: g, g+10, g+20 (a project recorded at census g began in the decade before it).
- Cohorts: 1950 to 1990, all with every one of these censuses and at least 50 municipalities.
- Cutoff c = 5, M = 5 log points. No published pooled number was available when this was set.
- Covariance: leave-one-province-out jackknife. Municipalities as independent units only for comparison.

Useful only if: (1) the pooled effect is clearly nonzero, (2) the pooled pre-trend passes (p > .05) while cohorts differ (p < .05), (3) the cutoff keeps some cohorts and drops others, (4) the adjusted interval with M = 5 excludes zero or the pooled estimate.
Robustness, fixed now: comparison within province, post g and g+10 (cohorts to 2000), pre-years 3 and 2 censuses before (cohorts 1940 on), without cohort 1950, cutoffs 2.5, 7.5, 10.
