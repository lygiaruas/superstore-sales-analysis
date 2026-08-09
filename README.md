# Superstore Sales Analysis

## About the Project

This project presents an exploratory and statistical analysis of Superstore sales data using Python.

The analysis investigates sales patterns, temporal variation, product performance, and statistical differences across years and months.

## Data Source

The dataset used in this project is publicly available on Kaggle and is used for educational and analytical purposes.

The data is a publicly accessible dataset and does not contain personally identifiable information.

## Objectives

- Explore sales patterns over time
- Analyze monthly and yearly sales performance
- Compare sales distributions across years
- Identify statistically significant differences
- Apply appropriate statistical methods to support the analysis
- Develop reproducible data analysis workflows using Python

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook

## Statistical Analysis

The project includes exploratory data analysis and statistical testing.

A Friedman test was used to evaluate differences in monthly sales among the four years. When significant differences were identified, post-hoc pairwise comparisons with Holm adjustment were performed.

The Friedman test indicated a statistically significant difference in monthly sales among the four years (χ² = 23.30, p < 0.001).

After Holm adjustment, significant differences were identified between:

- 2014 vs. 2017
- 2015 vs. 2016
- 2015 vs. 2017

No statistically significant differences were detected between 2014 and 2015, 2014 and 2016, or 2016 and 2017 after adjustment for multiple comparisons.

## Project Structure

```text
superstore-sales-analysis/
│
├── data/
│   └── Sample - Superstore.csv
│
├── 01_exploracao_final.ipynb
├── download_data.py
└── .gitignore

## How to Run

1. Clone this repository.
2. Install the required Python libraries.
3. Open `01_exploracao_final.ipynb` in Jupyter Notebook or Visual Studio Code.
4. Run the notebook cells sequentially.

Author: lygiaruas
