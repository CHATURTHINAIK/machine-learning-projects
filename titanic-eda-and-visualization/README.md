# Titanic EDA & Visualization

Exploratory data analysis and foundational visualization notebooks using the classic **Titanic dataset** (891 passenger rows, 12 columns).

## Folder Structure

```text
titanic-eda-and-visualization/
├── data/
│   └── TitanicDataset.csv       # 891 rows × 12 columns
├── notebooks/
│   ├── 01_titanic_pandas_exploration.ipynb
│   └── 02_titanic_visualization.ipynb
└── README.md
```

## Notebooks

1. **`notebooks/01_titanic_pandas_exploration.ipynb`**
   - Initial data inspection and pandas exploration on `TitanicDataset.csv`.
2. **`notebooks/02_titanic_visualization.ipynb`**
   - Plots a histogram of passenger `Age` and a scatter plot of `Age` vs. `Fare` using `matplotlib`.

> For a logistic regression baseline trained on this same dataset, see [../ml-foundations-practice/assessment/part2_titanic_logistic_regression.ipynb](../ml-foundations-practice/assessment/part2_titanic_logistic_regression.ipynb).

## How to Run

Open notebooks from inside `notebooks/`:

```bash
jupyter notebook notebooks/01_titanic_pandas_exploration.ipynb
jupyter notebook notebooks/02_titanic_visualization.ipynb
```

**Requirements:** `numpy`, `pandas`, `matplotlib`, `jupyter`.
