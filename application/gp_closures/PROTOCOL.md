# GP practice closures in England: rules fixed before any estimate was computed (2026-12-20)

Source: Dickson, Hobolt, De Vries and Cremaschi (APSR 2026), Dataverse 10.7910/DVN/PTS4YM, file gp_patient_survey_panel (CC0).
Seen so far: cohort sizes, overall means and yearly means of the outcomes, and the paper's reported effect (1 to 2 points). No pre-trend or cohort estimate.

- Unit: GP practice. Treatment year g: first closure of a practice in the same MSOA (variable gvar). Sample: practices surveyed in every year 2012-2023 with both outcomes observed.
- Outcomes (percentage points): A = share with a positive overall experience (primary). B = share with a negative experience making an appointment (secondary).
- Comparison: never-treated practices. Base year g-1. Cohort effects weighted by cohort size.
- Pre-trend years: -4, -3, -2. Post years: 1, 2, 3 (survey fieldwork is early in the year, so year 0 is mostly before the closure).
- Cohorts: 2016 to 2020, all that have every one of these years.
- Cutoff c = 1 point, M = 1 point. About half of the reported effect, the same proportion as 3 against 6.7 in the shale study.
- Covariance: leave-one-local-authority-out jackknife (treated and controls together). Practices as independent units shown only for comparison.
- Interval: the paper's selection-adjusted interval, widened by M.

Useful as the paper's application only if, for outcome A:
1. the pooled effect is clearly different from zero,
2. the pooled pre-trend passes (p > .05) while cohorts differ in pre-trends (p < .05),
3. the cutoff keeps some cohorts and drops others,
4. the adjusted interval with M = 1 excludes zero or excludes the pooled estimate.
If 2 fails, the design does not show hidden cohort trends and is not used for that claim. B is reported whatever A shows, but cannot replace it silently.

Robustness, fixed now: comparison within local authority; pre-years -5 to -2 (cohorts 2017-2020); post years 1-2 (cohorts 2016-2021); cutoffs .5, .75, 1.5, 2; all practices observed in the needed years instead of the balanced panel.
