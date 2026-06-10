# EDA Report — Titanic Dataset
### CodeAlpha Data Analytics Internship | Task 2
**Author:** [Your Name] | **Date:** June 2026

---

## 1. Introduction

This report presents the findings of an Exploratory Data Analysis (EDA) performed on the
**Titanic Passenger Survival Dataset**. The Titanic sank on April 15, 1912, after colliding
with an iceberg. Of the 2,224 passengers and crew aboard, only 710 survived.

This dataset contains information about **891 passengers** and the goal is to uncover
patterns and factors that influenced survival.

---

## 2. Dataset Overview

| Property         | Value                      |
|------------------|----------------------------|
| Total Passengers | 891                        |
| Total Features   | 15 (12 after cleaning)     |
| Survival Rate    | 38.4%                      |
| Missing Values   | age (19.9%), deck (77.2%)  |
| Duplicates       | 0                          |

---

## 3. Meaningful Questions Asked

Before analysis, the following research questions were identified:

1. **Q1:** Did gender affect survival? (Women/Children first rule)
2. **Q2:** Did passenger class (rich vs poor) affect survival?
3. **Q3:** Did age play a role? Were children saved first?
4. **Q4:** Did family size affect chances of survival?
5. **Q5:** Did ticket fare correlate with survival?
6. **Q6:** Did port of embarkation matter?
7. **Q7:** Were there anomalies in fare or age distributions?

---

## 4. Data Quality Issues Found

| Issue                   | Column   | Action Taken                     |
|-------------------------|----------|----------------------------------|
| 177 missing values (20%)| `age`    | Filled with median age (28 yrs)  |
| 687 missing values (77%)| `deck`   | Column dropped (too many missing)|
| 2 missing values        | `embarked`| Filled with mode ('S')          |
| 0 duplicates            | All      | No action needed                 |

**Observation:** The `deck` column had 77% missing data — retaining it would introduce
significant bias. Dropping it was the correct decision.

---

## 5. Descriptive Statistics

### Numerical Columns Summary

| Statistic | Age   | Fare    | SibSp | Parch |
|-----------|-------|---------|-------|-------|
| Mean      | 29.36 | 32.20   | 0.52  | 0.38  |
| Median    | 28.00 | 14.45   | 0.00  | 0.00  |
| Std Dev   | 13.20 | 49.69   | 1.10  | 0.81  |
| Min       | 0.42  | 0.00    | 0.00  | 0.00  |
| Max       | 80.00 | 512.33  | 8.00  | 6.00  |

**Observation:** Fare has a very high standard deviation (49.69) indicating huge
inequality — some passengers paid over 512 GBP while others paid 0.

### Categorical Columns Summary

| Column   | Categories        | Most Common      |
|----------|-------------------|------------------|
| sex      | male, female      | male (64.8%)     |
| pclass   | 1, 2, 3           | 3rd class (55.1%)|
| embarked | S, C, Q           | Southampton (72%)|
| survived | 0 (No), 1 (Yes)   | 0 (61.6%)        |

---

## 6. Key Findings & Observations

### Finding 1 — Gender & Survival (Q1)
![Gender vs Survival](../visualizations/04_bivariate_analysis.png)

- **Women survival rate: 74.2%** vs **Men survival rate: 18.9%**
- This confirms the "Women and Children First" maritime protocol.
- **Observation:** Gender is the STRONGEST predictor of survival in this dataset.

---

### Finding 2 — Passenger Class & Survival (Q2)

| Class | Survival Rate |
|-------|---------------|
| 1st   | 63.0%         |
| 2nd   | 47.3%         |
| 3rd   | 24.2%         |

- **Observation:** Wealth/social class had a significant impact on who survived.
  1st class passengers had better cabin locations (closer to lifeboats) and
  likely received priority boarding.

---

### Finding 3 — Age & Survival (Q3)

- Children under 10 had noticeably higher survival rates.
- The age distributions of survivors vs non-survivors overlap significantly,
  suggesting age alone is not the primary factor.
- **Observation:** Age plays a secondary role, mainly important for children.

---

### Finding 4 — Family Size & Survival (Q4)

| Family Size | Survival Rate |
|-------------|---------------|
| 1 (alone)   | ~30%          |
| 2-4 members | ~50-72%       |
| 5+ members  | ~16%          |

- **Observation:** Small families (2–4) had the best survival rates. Very large
  families struggled to find enough lifeboat space for everyone. Solo travellers
  had no one to assist them in the chaos.

---

### Finding 5 — Fare & Survival (Q5)

- Survived passengers paid a **median fare of 26.0 GBP** vs 10.5 GBP for non-survivors.
- Fare has a **positive correlation with survival (r = +0.257)**.
- **Observation:** Higher fare = better cabin location = closer to lifeboats.
  This reinforces that socioeconomic status affected survival.

---

### Finding 6 — Embarkation Port (Q6)

| Port        | Survival Rate |
|-------------|---------------|
| Cherbourg   | 55.4%         |
| Queenstown  | 38.9%         |
| Southampton | 33.7%         |

- **Observation:** Cherbourg had the highest survival rate because most 1st class
  passengers boarded there.

---

### Finding 7 — Outliers (Q7)

| Column | Outliers | % of Data |
|--------|----------|-----------|
| Fare   | 116      | 13.0%     |
| Age    | 11       | 1.2%      |
| SibSp  | 46       | 5.2%      |
| Parch  | 56       | 6.3%      |

- **Observation:** Fare has the most outliers — max ticket was 512.33 GBP (likely
  a luxury suite). These outliers should be noted but not removed for EDA purposes
  as they represent real passenger data.

---

## 7. Correlation Analysis

| Feature     | Correlation with Survival |
|-------------|---------------------------|
| fare        | +0.257 (positive)         |
| parch       | +0.082 (weak positive)    |
| sibsp       | -0.035 (negligible)       |
| age         | -0.077 (weak negative)    |
| pclass      | -0.338 (negative)         |

**Key Insight:** `pclass` has the strongest negative correlation — higher class number
(3rd class = poor) means LOWER survival probability.

---

## 8. Hypothesis Testing

### Test: Chi-Square Test of Independence

**Research Question:** Does gender significantly affect survival on the Titanic?

| Item                | Value                    |
|---------------------|--------------------------|
| H0 (Null)           | Gender does NOT affect survival |
| H1 (Alternate)      | Gender DOES affect survival |
| Test Used           | Chi-Square (χ²) Test     |
| Chi2 Statistic      | 260.71                   |
| P-Value             | 1.20 × 10⁻⁵⁸             |
| Significance Level  | 0.05                     |
| **Decision**        | **REJECT H0**            |

**Conclusion:** Since p-value (≈ 0) < 0.05, we **reject the null hypothesis**.
Gender significantly affects survival probability. This result is statistically
significant with overwhelming confidence.

---

## 9. Limitations

1. This is historical data from 1912 — conclusions cannot be generalized.
2. The `deck` column with 77% missing values was dropped, losing potential insights.
3. We analyzed a subset of 891 passengers — actual Titanic had 2,224 people aboard.
4. Some data (cabin assignments, exact age) may have recording errors from 1912.

---

## 10. Conclusions

| Rank | Factor          | Impact on Survival |
|------|-----------------|--------------------|
| 1    | Gender (Female) | Very High (+)      |
| 2    | Passenger Class | High (1st > 3rd)   |
| 3    | Fare Paid       | Moderate (+)       |
| 4    | Family Size     | Moderate (2-4 best)|
| 5    | Age             | Low (children +)   |
| 6    | Embarkation     | Low (Cherbourg +)  |

**Final Conclusion:** Survival on the Titanic was strongly influenced by gender and
socioeconomic status. Women and 1st class passengers had dramatically better survival
rates, reflecting both the maritime code of conduct and the physical layout of the ship.

---

## 11. Visualizations Produced

| File | Description |
|------|-------------|
| `01_missing_values.png` | Missing value analysis chart |
| `02_univariate_numerical.png` | Numerical distributions |
| `03_univariate_categorical.png` | Categorical distributions |
| `04_bivariate_analysis.png` | Survival comparisons |
| `05_correlation_analysis.png` | Correlation heatmap |
| `06_outlier_detection.png` | IQR outlier detection |
| `07_hypothesis_test.png` | Chi-Square result |
| `08_eda_dashboard.png` | Complete dashboard |

---

*Report generated as part of CodeAlpha Data Analytics Internship — Task 2*
*Tools Used: Python, Pandas, Matplotlib, Seaborn, SciPy*
