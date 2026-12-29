# King County House Price Regression

Regression project on the **King County housing dataset** (21,613 rows, 22 columns) exploring feature engineering, leakage-free grouped splitting, cross-validation strategy comparisons, and log-target modeling.

## Folder Structure

```text
king-county-house-prices/
├── data/
│   ├── raw/                     # housing.csv + original X/y train/test split
│   ├── group_shuffle_splits/    # GroupShuffleSplit sets 1 & 2 (grouped by property id)
│   └── group_id_splits/         # GroupShuffleSplit sets 1 & 2 with saved group id files
├── notebooks/
│   ├── 01_data_preparation_and_splits.ipynb
│   ├── 02_baseline_models.ipynb
│   ├── 03_kfold_cv.ipynb
│   ├── 04_kfold_shuffle_cv.ipynb
│   ├── 05_group_kfold_zipcode_cv.ipynb
│   ├── 06_group_kfold_id_cv.ipynb
│   ├── 07_log_target_model.ipynb
│   └── 08_results_comparison.ipynb
├── notes/
│   └── log_target_prompt.txt    # Working notes for evaluating/saving the log-target model
├── results/
│   ├── group_shuffle/           # Baseline, KFold, Shuffled KFold & GroupKFold (zipcode) CSVs
│   └── group_id/                # GroupKFold (id) and log-target HistGradientBoosting CSVs
├── src/
│   └── preprocessing.py         # Reusable ColumnTransformer + Pipeline builder
└── README.md
```

## Key Components

- **`src/preprocessing.py`**: Defines `transform_data(cat_cols, num_cols, model, scale=False, dense=False)` with:
  - Categorical pipeline: `SimpleImputer(strategy='most_frequent')` + `OneHotEncoder(handle_unknown='ignore')`
  - Numerical pipeline: `SimpleImputer(strategy='median')` + optional `StandardScaler`
- **Feature Engineering (`01_data_preparation_and_splits.ipynb`)**:
  - Parses sale `date` into `sale_month`, `sale_year`, and `house_age = sale_year - yr_built` (keeps `-1` as valid info).
  - Replaces outlier `bedrooms > 10` with `NaN` for median imputation.
  - Adds binary `renovated_flag = (yr_renovated > 0).astype(int)`.
  - Uses `GroupShuffleSplit(n_splits=2, test_size=0.2, random_state=42)` grouped by property `id`.
- **Models Compared**: `BaselineMean`, `BaselineMedian`, `Ridge`, `RandomForestRegressor`, `HistGradientBoostingRegressor`, and log-transformed target `TransformedTargetRegressor(HistGradientBoostingRegressor, func=np.log, inverse_func=np.exp)`.

## Cross-Validation Results (Set 1)

### Baselines (`results/group_shuffle/result_baseline_*.csv`)
- **BaselineMean**: RMSE = **$364,874**, MAE = **$233,040**
- **BaselineMedian**: RMSE = **$375,387**, MAE = **$220,985**

### Shuffled KFold vs. GroupKFold by `zipcode` (`results/group_shuffle/result_set1_kfold_shuffle_gkfold_improvement.csv`)

| Model | Shuffled KFold RMSE | Shuffled KFold MAE | GroupKFold (`zipcode`) RMSE | GroupKFold (`zipcode`) MAE |
| :--- | :---: | :---: | :---: | :---: |
| Ridge | $160,968 | $96,020 | $217,428 | $137,427 |
| Random Forest | $132,312 | $69,327 | $150,978 | $83,316 |
| **HistGradientBoosting** | **$124,657** | **$67,082** | **$144,861** | **$79,997** |

> Grouping by `zipcode` yields higher (more realistic) errors than shuffled KFold because the model must generalize to unseen neighborhoods.

### GroupKFold by Property `id` (`results/group_id/`)

| Model | Mean MAE | Improvement vs. Median Baseline |
| :--- | :---: | :---: |
| Ridge | $95,935 | 56.6% |
| Random Forest | $68,637 | 68.9% |
| HistGradientBoosting | $66,435 | 69.9% |
| **Log-Target HistGradientBoosting** (`07_log_target_model.ipynb`) | **$64,361** (RMSE **$122,429**) | **70.9%** |

Across the 5 folds, the log-target model achieved R² scores ranging from **0.8598** to **0.8998** (`results/group_id/log_full_result_set1.csv`).

## How to Run

Open and run the notebooks in numerical order from inside `notebooks/` (so relative paths to `../src`, `../data`, and `../results` resolve properly):

```bash
jupyter notebook notebooks/01_data_preparation_and_splits.ipynb
```

**Requirements:** `numpy`, `pandas`, `scikit-learn`, `jupyter`.
