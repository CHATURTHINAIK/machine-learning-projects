# Machine Learning Projects

A structured collection of hands-on machine learning projects, experiments, and foundational exercises covering classification, regression, grouped cross-validation, threshold tuning, EDA, and core Python/NumPy/pandas workflows.

## Projects Overview

| Project | Task Type | Dataset | Key Models / Techniques | Best Highlight Result |
| :--- | :--- | :--- | :--- | :--- |
| **[Breast Cancer Classification](./breast-cancer-classification/)** | Binary Classification | Breast Cancer Wisconsin (`sklearn`, 569 rows × 30 features) | Logistic Regression, SVC (RBF), Random Forest, HistGradientBoosting; PR-curve threshold tuning | CV Acc **98.0%** (LogReg), ROC-AUC **0.994** (SVC); **98% Malignant recall** on test set |
| **[King County House Prices](./king-county-house-prices/)** | Regression | King County Housing (21,613 rows × 22 cols) | Ridge, Random Forest, HistGradientBoosting; `GroupShuffleSplit`, `GroupKFold` (`zipcode` & `id`), log-target `TransformedTargetRegressor` | **70.9% MAE reduction** vs. median baseline (MAE **$64,361**, RMSE **$122,429**, R² **0.86–0.90**) |
| **[California Housing Regression](./california-housing-regression/)** | Regression | California Housing (`sklearn`, 20,640 rows) | Linear Regression, Decision Tree, Random Forest; `Pipeline`, `GridSearchCV`, `joblib` persistence | **0.4706** CV RMSE / **0.4536** test RMSE (`RandomForestRegressor`, `max_features=2, n_estimators=200`) |
| **[MNIST Digit Classification](./mnist-digit-classification/)** | Binary, Multiclass & Multilabel | MNIST (70,000 28×28 images) | `SGDClassifier`, `SVC`, `OneVsRestClassifier`, `KNeighborsClassifier`; ROC & PR curves, confusion matrix error analysis | Binary "is 5": **0.9736** ROC-AUC; Multiclass SVC: ~**94.9%** CV acc; Multilabel KNN: **0.9467** macro F1 |
| **[Titanic EDA & Visualization](./titanic-eda-and-visualization/)** | EDA & Visualization | Titanic (`TitanicDataset.csv`, 891 rows × 12 cols) | `pandas` exploration, `matplotlib` histograms & scatter plots | Initial survival dataset analysis & feature distributions |
| **[ML Foundations Practice](./ml-foundations-practice/)** | Exercises & Assessment | Custom samples + Titanic copy | Python basics, NumPy (100 exercises & math helpers), pandas basics, milestone quiz & Titanic LogReg baseline | Self-contained scripts & reviewed Q&A (`written_test.md`) |

## Workspace Structure

```text
ML Projects/
├── README.md                          # Master overview (this file)
├── breast-cancer-classification/      # Binary tumor classification & recall threshold tuning
├── king-county-house-prices/          # Grouped CV & log-target house price regression
├── california-housing-regression/     # Pipelines, GridSearchCV tuning & saved models
├── mnist-digit-classification/        # Binary, multiclass & multilabel MNIST experiments
├── titanic-eda-and-visualization/     # Titanic pandas exploration & plots
└── ml-foundations-practice/           # Python, NumPy, pandas exercises & assessment
```

Each project folder is self-contained with its own `README.md`, `notebooks/`, and `data/` directories (plus `src/`, `models/`, `pipelines/`, or `results/` where applicable).

## Environment & Running Notebooks

Common dependencies across projects:

```bash
pip install numpy pandas matplotlib scikit-learn joblib jupyter
```

To run any project's notebooks, launch Jupyter and open the notebook from inside that project's `notebooks/` folder so all relative paths resolve cleanly:

```bash
cd <project-folder>
jupyter notebook
```

## Notes

- **Large files & `.gitignore`:** A single root [.gitignore](./.gitignore) excludes Python/Jupyter caches, virtual environments, serialized models (`*.pkl`, `*.joblib` — including `fine_tuned_forest.pkl` at ~261 MB and `rf_reg.pkl` at ~129 MB), and the cached MNIST CSVs (~238 MB total; re-fetch via `fetch_openml("mnist_784")`).
- **Notebook outputs:** Previously saved cell outputs were preserved during restructuring; only relative file paths inside code cells were updated to match the new layout.
