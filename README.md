# San Diego Business Tax Certificate Analysis

### Probability & Statistical Modelling | Python | SQLite

## About the Project

It started with a simple idea: What can we discover by analysing business data from a city?

I chose San Diego and worked with publicly available Business Tax Certificate records from the City of San Diego Open Data Portal.

This was my first independent project based on my own idea. I explored a large dataset, used Python for data analysis, applied statistical concepts, and documented my findings in a research report.

## Project Overview

- **Location:** San Diego, California, USA
- **Total Records:** 635,058
- **Industry Categories:** 1,335
- **Source Files:** 6 CSV files
- **Database:** SQLite (14 analytical tables)
- **Language:** Python

## Tools & Libraries

| Tool / Library | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data cleaning, merging and analysis |
| NumPy | Numerical and statistical calculations |
| Matplotlib | Data visualisation |
| SciPy | Statistical optimisation and logistic regression |
| SQLite3 | Database management |
| Seaborn | Visualisation library installed and explored |
| Scikit-learn | Installed and explored; not used in the final model due to a Windows DLL issue |
| VS Code | Development environment |
| Git & GitHub | Version control and project sharing |

## Data Preparation

I combined six CSV files into one dataset and:

- Checked missing values and duplicate account keys.
- Organised certificate statuses and industry categories.
- Prepared recorded business start years for analysis.
- Stored the records and analytical results in SQLite.

All 635,058 account keys were unique.

## Key Findings

### Certificate Status

| Status | Records | Percentage |
|---|---:|---:|
| Active | 59,390 | 9.35% |
| Cancelled | 575,612 | 90.64% |
| Pending | 56 | 0.01% |

### Top Industries

| Industry | Records |
|---|---:|
| Professional, Scientific & Technical Services | 43,536 |
| All Other Professional, Scientific & Technical Services | 34,993 |
| Janitorial Services | 20,199 |
| Other Personal Services | 11,041 |
| Management Consulting Services | 10,584 |

## Statistical Analysis

I applied the following concepts:

- Empirical Probability
- Conditional Probability
- Chi-Square Test of Independence
- Logistic Regression

**Chi-Square Results:**
- Statistic: 51,748.70
- Degrees of Freedom: 2,668
- P-value: p < 0.001

**Logistic Regression Performance:**

| Metric | Result |
|---|---:|
| Accuracy | 80.03% |
| Balanced Accuracy | 70.66% |
| Precision | 25.49% |
| Recall | 59.13% |
| F1 Score | 35.62% |

The logistic regression explored the relationship between recorded business start year and certificate status. It was an exploratory model, not a future closure prediction system.

## Visualisations

I created three main visualisations:

- Certificate Status Distribution
- Industry Status Comparison
- Yearly Industry Trends

## Limitations

- Certificate records do not necessarily represent currently operating businesses.
- A cancelled certificate does not confirm permanent business closure.
- The overall status distribution is not a business survival rate.
- The logistic regression used only one input feature.
- Statistical association does not prove causation.

## Conclusion

This project helped me work with real-world public data and apply Python, database management, probability, and statistical modelling concepts.

I started with my own idea and turned it into a complete data analysis project, from collecting and organising records to exploring patterns and presenting the findings.

## Data Source

City of San Diego Open Data Portal — Business Tax Certificates.

**Technologies:** Python | Pandas | NumPy | Matplotlib | SciPy | SQLite | GitHub
