# Wind farms and school district revenue: main version fixed 2026-12-20

Already seen: rougher versions of this design (schools within 5 to 20 km of a turbine, county cells), where the pooled effect on local
revenue was about +4 to +15 log points and the cohort pre-trends were spread more than placebos in the 5 km version.
Not seen: anything with turbines assigned to the district that contains them, which is the version below.

- Unit: school district, 1994-2020 (Census finance survey, Urban Institute file). Districts with at least 100 pupils.
- Treatment g: first year in which turbines standing inside the district boundary total at least 1 MW (USGS turbine database, t_cap).
- Outcome: 100 x log local revenue per pupil. Secondary: property tax, total revenue, capital outlay, enrollment.
- Comparison: districts of the same state that never had a turbine of any size. Base g-1, pre g-5 to g-2, post g to g+4.
- Cohorts 2000-2016 with at least 10 districts. Cohort weights: number of districts.
- Standard errors: clustered by state. Cutoffs 3, 5 and 7 log points, all reported, M = c.
- Cohort pre-trends judged against 500 design-matched placebos (random never-treated districts in the same state with the same dates),
  by the size-weighted spread of cohort pre-trends around the pooled one. The sup-t version over-rejects badly with state clusters.
- Then: thresholds 10 and 50 MW, without Texas, later-treated comparison, leave one cohort out.
