# California Housing Regression

End-to-end regression project predicting median California house values (`MedHouseVal`) using scikit-learn's **California Housing** dataset, covering exploratory data analysis, preprocessing pipelines, cross-validation, model persistence, and `GridSearchCV` hyperparameter tuning.

## Folder Structure

```text
california-housing-regression/
├── data/
│   ├── housing_cal.csv          # Full dataset (20,640 rows)
│   ├── housing_train.csv        # Training split (15,480 rows)
│   └── housing_test.csv         # Held-out test split (5,160 rows)
├── models/
│   ├── lin_reg.pkl              # Fitted LinearRegression model
│   ├── tree_reg.pkl             # Fitted DecisionTreeRegressor model
│   ├── rf_reg.pkl               # Fitted RandomForestRegressor model
│   └── fine_tuned_forest.pkl    # Best GridSearchCV RandomForest pipeline
├── notebooks/
│   ├── 01_eda_and_baseline_models.ipynb
│   ├── 02_hyperparameter_tuning.ipynb
│   └── 03_eda_and_stratified_split_draft.ipynb
├── pipelines/
│   ├── lin_pipe.pkl             # StandardScaler + LinearRegression pipeline
│   ├── tree_pipe.pkl            # StandardScaler + DecisionTreeRegressor pipeline
│   └── rf_pipe.pkl              # StandardScaler + RandomForestRegressor pipeline
├── src/
│   └── fetch_data.py            # Downloads classic handson-ml2 housing.tgz into data/raw/
└── README.md
```

## Workflow & Notebooks

1. **`notebooks/01_eda_and_baseline_models.ipynb`**
   - Loads `sklearn.datasets.fetch_california_housing`, inspects distributions and correlations, and creates train/test splits.
   - Evaluates a mean baseline, `LinearRegression`, `DecisionTreeRegressor`, and `RandomForestRegressor` with 5-fold cross-validation.
   - Wraps models in `StandardScaler` pipelines and saves both standalone models (`models/`) and pipelines (`pipelines/`) with `joblib`.
2. **`notebooks/02_hyperparameter_tuning.ipynb`**
   - Builds a full pipeline: `SimpleImputer(strategy="median")` → `StandardScaler` → `RandomForestRegressor(random_state=42)`.
   - Tunes `n_estimators` (`[100, 200]`) and `max_features` (`[2, 3, 4]`) via 5-fold `GridSearchCV`.
   - Inspects top feature importances (`MedInc`, `Latitude`, `AveOccup`, `Longitude`, `Unnamed: 0`).
   - Evaluates the best estimator on `data/housing_test.csv` and saves `models/fine_tuned_forest.pkl`.
3. **`notebooks/03_eda_and_stratified_split_draft.ipynb`**
   - Short draft notebook demonstrating income-category stratified splitting on the `handson-ml2` CSV (run `python src/fetch_data.py` first if you want to download `data/raw/housing.csv`).

## Results (RMSE, Lower Is Better)

| Model / Experiment | 5-Fold CV Mean RMSE | Notes |
| :--- | :---: | :--- |
| Baseline (Mean prediction) | 1.1569 | Training baseline |
| Linear Regression (scaled pipeline) | 0.7291 | SD = 0.0117 |
| Decision Tree (scaled pipeline) | 0.7216 | SD = 0.0180 (overfits train to ~0.0) |
| Random Forest (scaled pipeline) | 0.5023 | SD = 0.0133 |
| **Fine-Tuned Random Forest (`GridSearchCV`)** | **0.4706** | `max_features=2, n_estimators=200` |

**Final held-out test set RMSE** (`models/fine_tuned_forest.pkl`): **0.4536** (note: `Unnamed: 0` index column remained in the feature set during training — a good future improvement is dropping it before fitting).

## How to Run

```bash
# Optional: download the handson-ml2 raw housing.csv for notebook 03
python src/fetch_data.py

# Open notebooks from the notebooks/ directory
jupyter notebook notebooks/01_eda_and_baseline_models.ipynb
jupyter notebook notebooks/02_hyperparameter_tuning.ipynb
```

**Requirements:** `numpy`, `pandas`, `matplotlib`, `scikit-learn`, `joblib`, `jupyter`.
