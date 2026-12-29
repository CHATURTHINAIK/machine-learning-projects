# Breast Cancer Classification

Binary classification project using the scikit-learn **Breast Cancer Wisconsin** dataset to predict whether a tumor is **Malignant (0)** or **Benign (1)**, with a focus on high recall (≥ 0.98) for malignant cases.

## Folder Structure

```text
breast-cancer-classification/
├── data/
│   ├── X_train.csv              # 455 rows × 30 features (stratified 80% split)
│   ├── X_test.csv               # 114 rows × 30 features (stratified 20% split)
│   ├── y_train.csv              # Training labels (target: 0 = Malignant, 1 = Benign)
│   └── y_test.csv               # Test labels
├── notebooks/
│   ├── 01_data_preparation.ipynb
│   └── 02_model_training_and_evaluation.ipynb
├── results/
│   └── model_comparison_results.csv
└── README.md
```

## Workflow

1. **`notebooks/01_data_preparation.ipynb`**
   - Loads `sklearn.datasets.load_breast_cancer`.
   - Performs an 80/20 stratified train/test split (`random_state=42`).
   - Saves splits to `data/` and plots feature histograms.
2. **`notebooks/02_model_training_and_evaluation.ipynb`**
   - Builds reusable scikit-learn pipelines (with `StandardScaler` where appropriate).
   - Evaluates a custom `AlwaysMalignantClassifier` baseline alongside `LogisticRegression`, `SVC` (RBF kernel), `RandomForestClassifier`, and `HistGradientBoostingClassifier` using cross-validation.
   - Uses precision-recall curves (`cross_val_predict`) to select decision thresholds achieving recall ≥ 0.98 on the malignant class.
   - Evaluates the top models (`LogisticRegression` and `SVC`) on the held-out test set.

## Cross-Validation Results

From `results/model_comparison_results.csv`:

| Model | Accuracy | Precision | Recall | ROC-AUC | Threshold (Recall ≥ 0.98) | Threshold Precision |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Baseline (`AlwaysMalignant`) | 0.3736 | 0.3736 | 1.0000 | — | — | — |
| Logistic Regression | **0.9802** | **0.9828** | **0.9647** | 0.9935 | 0.1374 | 0.8836 |
| SVC (RBF) | 0.9714 | 0.9653 | 0.9588 | **0.9940** | -0.2955 | **0.9330** |
| Random Forest | 0.9560 | 0.9415 | 0.9353 | 0.9870 | 0.1300 | 0.7877 |
| HistGradientBoosting | 0.9714 | 0.9759 | 0.9471 | 0.9909 | 0.0076 | 0.8308 |

## Held-Out Test Set Highlights

At the cross-validated recall ≥ 0.98 thresholds (114 test samples: 42 Malignant, 72 Benign):

- **Logistic Regression** (`threshold = 0.1374`): Accuracy **0.92**, Malignant recall **0.98** (41/42 detected, 1 FN, 8 FP).
- **SVC (RBF)** (`threshold = -0.2955`): Accuracy **0.93**, Malignant recall **0.98** (41/42 detected, 1 FN, 7 FP), Malignant precision **0.85**.

## How to Run

Run notebooks from inside the `notebooks/` directory:

```bash
jupyter notebook notebooks/01_data_preparation.ipynb
jupyter notebook notebooks/02_model_training_and_evaluation.ipynb
```

**Requirements:** `numpy`, `pandas`, `matplotlib`, `scikit-learn`, `jupyter`.
