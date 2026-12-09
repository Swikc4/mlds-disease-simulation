# Project findings

Machine Learning and Data Science Club | Baruch College

## Research question

How closely does our disease simulation match real outbreaks of measles, influenza and COVID-19? Can simulation data help us predict what happens next?

## Week 1: SIR and SEIR

We started with 100 people and one infectious person. We ran both mathematical models for 30 days. By day 30, SIR had about 31 infectious people and SEIR had about 8. Adding an exposed stage slowed the outbreak in this example. The inputs were teaching assumptions.

## Week 2: Virtual town

We followed individual people for 60 days. Infectious residents met people randomly, and a meeting could pass on the infection. Changing the random seed can change the results. This helped us understand why an outbreak does not always follow a smooth curve.

## Week 3: Comparing diseases

We used different infection chances and disease durations for measles, influenza and COVID-19. These were working model settings, not all directly measured values. The infection chance per meeting is not the same as R0. The saved comparison output in the Week 3 notebook is outdated: it says parameters are missing, although the current code contains them. Rerun the notebook before using its graph or quoting its peak counts.

## Week 4: Interactive town

We added controls for vaccination and staying home. These let us explore how fewer susceptible people and fewer contacts can change an outbreak. Vaccine protection is assumed to be complete in this model. The CSV in the results folder is a practice example, not evidence of real vaccine effectiveness.

## Week 5: Comparing with historical records

We compared eight weeks of simulated new infections with reported historical counts. We used each week's share of the eight-week total so that the different population sizes would not dominate the graph.

| Disease | Simulation peak | Historical peak |
| --- | --- | --- |
| Measles | Week 3 | Week 6 |
| Influenza A | Week 1 | Week 6 |
| COVID-19 | Week 1 | Week 4 |

All three simulated outbreaks peaked too early in these selected windows. We also used linear regression to predict the reporting index and a decision tree to predict whether reports increased.

The saved linear regression output has a mean absolute error of 138.8 index points. The notebook gives an expected decision tree accuracy of about 33% on six test rows. That small test cannot establish reliable forecasting performance.

## Additional analysis in Week 5, Part 6

We expanded the historical dataset to 20,121 usable observations and tested whether simulated COVID-19 incidence added information to historical reports. The notebook documents 1,000 simulated runs across 25 hypothetical control combinations.

The following are documented review-run results, not a new independent test:

| COVID-19 direction model | Accuracy |
| --- | ---: |
| Previous trend baseline | 63.89% |
| Historical data only | 67.36% |
| Simulation only | 66.32% |
| Historical and simulation data | 68.75% |

Adding simulation data increased raw accuracy by about 1.39 percentage points (four more correct predictions out of 288). It did not improve balanced accuracy or F1. For numerical case forecasts, the scaled town had a mean absolute error of 179,713, compared with 46,651 for the simple method that predicts the next count will equal the current count. Lower error is better.

Earlier exploratory scores for individual diseases used different settings and samples, so they should not be treated as one validated result.

## Separate showcase experiment: a larger town

Our showcase notes describe seven town designs and 7,000 runs. The original COVID-19 town peaked in week 1; a 1,000-person town peaked in week 2; grouping residents moved the peak to week 3; calibration moved it to week 4, matching the chosen historical window. The calibrated town reportedly achieved about 64% direction accuracy versus about 67% for the historical model. None of the new designs reportedly beat that historical model.

The code and outputs for this separate experiment are not in the current repository. These figures are taken from the showcase notes and have not been independently checked here. They should be treated as preliminary until the experiment is uploaded and tested on new data.

## Conclusion

Our town helped us understand how an outbreak spreads, but we did not establish that it improves real outbreak predictions. Matching the timing of an outbreak is not the same as predicting future cases.

Our model uses a closed population, simple contacts, fixed disease settings and no reinfection or imported infections. Reported cases also differ from actual infections. Future work should use more realistic contact and immunity information, compare against simple forecasting methods, and test on historical periods not used to choose model settings.

See the [Week 5 notebook](../assignments/Week_05_Visual_ML.ipynb) for methods and historical data sources, and the [research notes](../research/README.md) for disease settings.
