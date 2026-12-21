# Log of the search for a second application (2026-12-19 to 2026-12-21)

Effects are 100 x log unless stated. "flat" is the p value for a zero pooled pre-trend. "spread" is the share of design-matched placebos
(random untreated units, same strata and dates) whose cohort pre-trends are spread more than the actual ones. LATT is the kept-cohort effect.

**Warning on the `***` flag in logs/.** It uses a sup-t test of equal cohort pre-trends. With state or county clusters and many small cohorts
this test rejects in 20 to 100 percent of placebos. Read the placebo numbers instead. Designs 1 to 20 were first screened with that flag.

| # | Design | Result |
|---|---|---|
| 1 | Last bank branch closes, ZIP establishments and jobs | pooled pre-trend rejected |
| 2 | Ridesharing and crime | effect about zero |
| 3 | Airline entry (Southwest, AirTran, JetBlue, Spirit, others), exit and monopoly routes, fares | same story after the screen, or too few |
| 4 | Bank S-corporation conversion | pooled pre-trend rejected |
| 5 | Superfund listing, cleanup, deletion, house prices | effect about zero |
| 6 | Walmart opening, house prices | pooled pre-trend rejected |
| 7 | Solar farms, house prices | cohorts do not differ |
| 8 | Wind farms, house prices | effect about zero |
| 9 | Wildfires, house prices | -1.4 (0.8), not significant with state clusters |
| 10 | First charter school, house prices | +0.6 (0.25), spread < .005, but placebo p of the effect .10 to .26 |
| 11 | Test-optional admissions | fails |
| 12 | College adds football | cohorts do not differ |
| 13 | College becomes university | +3.4 (1.1), cohorts of 10 to 25 colleges, noisy |
| 14 | First graduate program | pooled pre-trend rejected |
| 15 | First doctorate | same story, relabelled degrees |
| 16 | Two-year college adds bachelor degree | nothing |
| 17 | Trade agreements, trade flows | no effect |
| 18 | Subsidised housing renovation (LIHTC), house prices | +0.9 to +1.1, spread .015 to .08, LATT about 0 at some cutoffs. Kept cohorts sit at the housing peak |
| 19 | Charter opening, nearby public school enrollment | -2 to -4, LATT the same. Cohorts no more spread than placebos |
| 20 | School closure, and new public school, nearby enrollment | pooled pre-trend rejected in most versions |
| 21 | Wind farms, school district revenue | ring versions looked promising. Version fixed in advance (wind_schools/PROTOCOL.md) fails: flat .006, spread .96 |
| 22 | Solar farms, school revenue | about zero |
| 23 | Shale, school revenue | pooled pre-trend rejected |
| 24 | National to state bank charter | +14 loans, cohorts do not differ once entry is coded cleanly. LATT the same |
| 25 | School becomes schoolwide Title I, or magnet | pooled pre-trend rejected, or same story |
| 26 | School closure, house prices | effect about zero |
| 27 | New public school, house prices | -0.74 (0.19), flat .91, spread < .005, LATT -1.5 (0.3). Not causal: effects follow the housing cycle (-4.3 for 2007, +2.9 for 2014), and the pooled effect turns positive without the 2004 to 2009 cohorts |
| 28 | First hospital closure, county income per head | -0.42 (0.12), spread .05, not robust to the definition (-0.23 (0.16)) |
| 29 | Critical-access hospital conversion, county outcomes | pooled pre-trend rejected |
| 30 | Democratisation, GDP and infant mortality | too few countries per cohort |
| 31 | Coal plant closure, nearby SO2 | version fixed in advance (coal_so2/PROTOCOL.md) fails: flat < .001. The 40 km variant passes: -20 (4), LATT -33 to -40 |
| 32 | Coal closure and gas opening, PM2.5, NO2, ozone, PM10 | pooled pre-trend rejected, no effect, or too few |
| 33 | Health teams in El Salvador, hospitalisations | three cohorts only |
| 34 | **Fracking within shale play (Bartik et al., openICPSR 231454)** | **population +1.70 (0.36), LATT +0.74 (0.29). See bartik_shale/README.md** |

Before this round: shale by state, GP practice closures (fails), Spanish irrigation (fails), and the published designs listed elsewhere.
Not run: Peru school internet (openICPSR 166421, on disk, the school panel has to be rebuilt from raw files), Brazil CAPS, Italian railways.
| 35 | Within-play fracking, county house prices (FHFA) | ATT +2.83 (0.50), LATT +2.45 (0.61), same story. Tract version: pooled pre-trend rejected |
