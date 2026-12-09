# From Simulation to Prediction: Modelling Infectious Disease Outbreaks

Machine Learning and Data Science Club | Baruch College

## About the project

Over five weeks, we built a virtual town to study measles, influenza and COVID-19. We wanted to find out how closely our simulation matched real outbreaks and whether it could help us make better predictions.

## What we did

| Week | Notebook | Goal |
| --- | --- | --- |
| 1 | [SIR and SEIR](assignments/Week_01_SIR_SEIR_Models.ipynb) | Learn how infections spread using mathematical models. |
| 2 | [Virtual town](assignments/Week_02_Assignment.ipynb) | Simulate individual people and random meetings. |
| 3 | [Compare diseases](assignments/Week_03_Compare_Diseases.ipynb) | Use different disease settings in the same town. |
| 4 | [Interactive controls](assignments/Week_04_Intereactive_Sliders.ipynb) | Explore vaccination and staying home. |
| 5 | [Machine learning](assignments/Week_05_Visual_ML.ipynb) | Compare historical outbreaks and test prediction models. |

## What we found

Our simulated outbreaks peaked earlier than the selected real outbreaks. Adding simulation data to historical COVID-19 data gave a small improvement in raw direction accuracy in one exploratory test, but did not improve other classification measures. Our numerical forecast performed worse than a simple historical baseline.

We also explored larger and more structured towns separately for the showcase. Those experiments are preliminary and their code is not yet included here.

Read the [full findings and limitations](results/README.md).

## How to run the project

1. Open the notebooks in Jupyter or Google Colab.
2. Install the required packages if needed: `pip install numpy pandas matplotlib scikit-learn ipywidgets`.
3. Run each notebook from top to bottom, starting with Week 1.
4. Use the [learning guides](learning/README.md) for explanations of the code and concepts.
5. Compare the outputs with the findings. Some saved outputs may be outdated; rerun the relevant cells before using them.

## Other resources

- [Research and disease settings](research/README.md)
- [Learning materials](learning/README.md)
- [Submission guide](SUBMISSION_GUIDE.md)
- [Team submissions](written_assignments/)
- [Earlier written explanations](written_explanations/)
- [Meeting notes](meetings/)

Final showcase: December 10, 2026.

This is an educational project, not a validated public health forecasting system.
