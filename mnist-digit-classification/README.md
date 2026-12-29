# MNIST Digit Classification

Classification experiments on the **MNIST handwritten digits** dataset (70,000 grayscale 28×28 images flattened into 784 pixel features), progressing from binary detection to multiclass and multilabel classification.

## Folder Structure

```text
mnist-digit-classification/
├── data/
│   ├── mnist_X_train.csv        # 56,000 × 784 pixel features (~190 MB)
│   ├── mnist_X_test.csv         # 14,000 × 784 pixel features (~48 MB)
│   ├── mnist_y_train.csv        # Training digit labels (0–9)
│   └── mnist_y_test.csv         # Test digit labels (0–9)
├── notebooks/
│   ├── 01_binary_classifier_is_5.ipynb
│   └── 02_multiclass_and_multilabel.ipynb
└── README.md
```

> **Note on repository size:** The cached CSVs in `data/` total ~238 MB. If uploading to GitHub, consider adding `mnist-digit-classification/data/*.csv` to `.gitignore` (GitHub rejects individual files over 100 MB without Git LFS) and fetching via `sklearn.datasets.fetch_openml("mnist_784")` when running the notebooks.

## Notebooks & Key Results

### 1. `notebooks/01_binary_classifier_is_5.ipynb` — Binary Classification ("Is 5?")
- Compares a dummy `Never5Classifier` (~91.0% accuracy across 3 folds) against a `StandardScaler` + `SGDClassifier(random_state=42)` pipeline.
- **Default SGD threshold (3-fold CV):**
  - Precision: **0.8720**
  - Recall: **0.7768**
  - F1-score: **0.8217**
  - Confusion matrix: `[[50374, 576], [1127, 3923]]`
- **Precision-Recall threshold tuning** (targeting ≥ 90% precision, `threshold = 24.885`):
  - Precision: **0.9000** | Recall: **0.7220** | F1-score: **0.8012**
  - Also verifies precision, recall, and F1 manually from confusion matrix counts.
- **ROC curve:** ROC-AUC = **0.9736**.

### 2. `notebooks/02_multiclass_and_multilabel.ipynb` — Multiclass & Multilabel Classification
- **Multiclass (0–9 digits):**
  - `SVC` (one-vs-one, subset `X_small`): 3-fold CV accuracy **[0.9466, 0.9442, 0.9556]**
  - `OneVsRestClassifier(SVC())` (subset `X_small`): 3-fold CV accuracy **[0.9406, 0.9394, 0.9496]**
  - `SGDClassifier` pipeline + normalized confusion matrix error analysis.
- **Multilabel (`digit >= 7` and `digit is odd`):**
  - `KNeighborsClassifier`:
    - Macro F1: **0.9467**
    - Weighted F1: **0.9499**
    - Per-label F1: **[0.9342, 0.9591]**

## How to Run

Open notebooks from inside `notebooks/`:

```bash
jupyter notebook notebooks/01_binary_classifier_is_5.ipynb
jupyter notebook notebooks/02_multiclass_and_multilabel.ipynb
```

**Requirements:** `numpy`, `pandas`, `matplotlib`, `scikit-learn`, `jupyter`.
