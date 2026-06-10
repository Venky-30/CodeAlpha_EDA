# Titanic EDA - CodeAlpha Internship

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?style=for-the-badge&logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-11557c?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13%2B-4c72b0?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> **CodeAlpha Data Analytics Internship — Task 2: Exploratory Data Analysis (EDA)**
> A complete, beginner-friendly EDA project on the Titanic dataset with visualizations, hypothesis testing, and actionable insights.

---

## Table of Contents
- [Project Overview](#project-overview)
- [Dataset Information](#dataset-information)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [How to Run](#how-to-run)
- [EDA Steps Covered](#eda-steps-covered)
- [Key Findings](#key-findings)
- [Visualizations](#visualizations)
- [Hypothesis Testing](#hypothesis-testing)
- [Technologies Used](#technologies-used)
- [Author](#author)

---

## Project Overview

This project performs a thorough **Exploratory Data Analysis (EDA)** on the famous **Titanic dataset**.
The goal is to understand:
- What factors influenced passenger survival?
- Are there patterns related to gender, class, age, or family size?
- What data quality issues exist, and how can we address them?

This project was completed as **Task 2** of the **CodeAlpha Data Analytics Internship**.

---

## Dataset Information

| Attribute       | Details                                      |
|-----------------|----------------------------------------------|
| **Name**        | Titanic Passenger Survival Dataset            |
| **Source**      | Seaborn Built-in / Kaggle                    |
| **Rows**        | 891 passengers                               |
| **Columns**     | 15 features (after loading)                  |
| **Target**      | `survived` (0 = No, 1 = Yes)                 |
| **License**     | Public Domain                                |

### Key Columns

| Column      | Description                           | Type        |
|-------------|---------------------------------------|-------------|
| `survived`  | Survival status (0=No, 1=Yes)         | Binary      |
| `pclass`    | Passenger class (1=1st, 2=2nd, 3=3rd) | Categorical |
| `sex`       | Gender (male/female)                  | Categorical |
| `age`       | Age in years                          | Numerical   |
| `sibsp`     | # of siblings/spouse aboard           | Numerical   |
| `parch`     | # of parents/children aboard          | Numerical   |
| `fare`      | Ticket fare in GBP                    | Numerical   |
| `embarked`  | Port of embarkation (C/Q/S)           | Categorical |

---

## Project Structure

```
titanic-eda/
|
|-- data/
|   |-- titanic.csv                  # Dataset (auto-generated on first run)
|
|-- notebooks/
|   |-- eda_analysis.py              # Main EDA script (fully commented)
|
|-- visualizations/
|   |-- 01_missing_values.png        # Missing value analysis
|   |-- 02_univariate_numerical.png  # Age, Fare, SibSp, Parch distributions
|   |-- 03_univariate_categorical.png# Gender, Class, Embarked bar charts
|   |-- 04_bivariate_analysis.png    # Survival vs all key features
|   |-- 05_correlation_analysis.png  # Correlation heatmap
|   |-- 06_outlier_detection.png     # IQR outlier box plots
|   |-- 07_hypothesis_test.png       # Chi-Square gender vs survival
|   |-- 08_eda_dashboard.png         # Complete EDA dashboard
|
|-- report/
|   |-- EDA_Report.md                # Detailed written report
|
|-- requirements.txt                 # Python dependencies
|-- README.md                        # This file
```

---

## Installation & Setup

### Step 1 — Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/titanic-eda.git
cd titanic-eda
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Run the EDA Script
```bash
python notebooks/eda_analysis.py
```

> **Note:** The dataset is automatically downloaded via Seaborn on first run and saved to `data/titanic.csv`.

---

## EDA Steps Covered

| Step | Description                          | CodeAlpha Requirement Met         |
|------|--------------------------------------|-----------------------------------|
| 1    | Dataset Loading & Structure          | Explore data structure            |
| 2    | Missing Value & Duplicate Analysis   | Detect data quality issues        |
| 3    | Descriptive Statistics               | Statistical summaries             |
| 4    | Meaningful Questions                 | Ask meaningful questions          |
| 5    | Univariate Analysis                  | Identify trends & patterns        |
| 6    | Bivariate Analysis                   | Identify trends & patterns        |
| 7    | Correlation Analysis                 | Test assumptions                  |
| 8    | Outlier Detection (IQR Method)       | Detect anomalies                  |
| 9    | Hypothesis Testing (Chi-Square)      | Test hypotheses                   |
| 10   | EDA Dashboard                        | Visualizations                    |

---

## Key Findings

1. **Gender**: Women survived at **74.2%** vs men at **18.9%** — "Women and children first" rule confirmed.
2. **Passenger Class**: 1st class survival rate (**63%**) was 2.5x higher than 3rd class (**24%**).
3. **Age**: Children under 10 had higher survival rates; the elderly had lower rates.
4. **Family Size**: Passengers with 2–4 family members survived better than solo travellers.
5. **Fare**: Higher ticket prices strongly correlate with better survival chances.
6. **Embarkation**: Cherbourg passengers had the highest survival rate (rich passengers).
7. **Data Issues**: `deck` column had 77% missing values and was dropped.

---

## Visualizations

| Chart | Description |
|-------|-------------|
| `01_missing_values.png` | Bar chart & heatmap of missing data |
| `02_univariate_numerical.png` | Histograms + KDE + box plots for numerical columns |
| `03_univariate_categorical.png` | Bar charts for categorical columns |
| `04_bivariate_analysis.png` | 6-panel survival comparison across all features |
| `05_correlation_analysis.png` | Pearson correlation heatmap |
| `06_outlier_detection.png` | IQR-based outlier detection |
| `07_hypothesis_test.png` | Chi-Square test: Gender vs Survival |
| `08_eda_dashboard.png` | Full EDA summary dashboard |

---

## Hypothesis Testing

**Test:** Chi-Square Test of Independence

| Item              | Value         |
|-------------------|---------------|
| H0 (Null)         | Gender does NOT affect survival |
| H1 (Alternate)    | Gender DOES affect survival |
| Test Used         | Chi-Square Test |
| Chi2 Statistic    | ~260.71        |
| P-Value           | < 0.00001      |
| Result            | **REJECT H0** — Gender significantly affects survival |

---

## Technologies Used

- **Python 3.8+**
- **Pandas** — Data manipulation
- **NumPy** — Numerical operations
- **Matplotlib** — Plotting & charts
- **Seaborn** — Statistical visualizations
- **SciPy** — Statistical hypothesis testing

---

## Author

**[Your Name]**
- CodeAlpha Data Analytics Intern
- GitHub: [github.com/YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- LinkedIn: [linkedin.com/in/YOUR_PROFILE](https://linkedin.com/in/YOUR_PROFILE)

---

*This project was completed as part of the CodeAlpha Data Analytics Internship Program.*
