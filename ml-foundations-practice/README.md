# ML Foundations Practice

Foundational Python, NumPy, pandas exercises, and a milestone assessment built while learning core machine learning concepts.

## Folder Structure

```text
ml-foundations-practice/
├── python_basics/
│   ├── comprehensions.py        # List & dict comprehension exercises
│   ├── csv_avg.py               # Computes average marks from sample.csv
│   ├── defaults.py              # Function default argument demo
│   ├── group.py                 # Groups names by first letter into a dict
│   ├── safe_parse.py            # Input validation & FileNotFoundError handling
│   ├── word_freq.py             # Word frequency counter on data.txt
│   ├── data.txt                 # Sample paragraph for word_freq.py
│   ├── sample.csv               # Sample subject/marks CSV for csv_avg.py
│   └── test.txt                 # Short text sample used by assessment part 3
├── numpy/
│   ├── numpy_basics.ipynb       # Array creation, shapes, reshaping, slicing
│   ├── numpy_exercises_100.ipynb # Selected exercises from "100 numpy exercises"
│   └── numpy_math_helpers.ipynb # Euclidean distance, mean, normalize, cosine similarity
├── pandas/
│   └── pandas_basics.ipynb      # DataFrame & Series creation basics
├── assessment/
│   ├── data/
│   │   └── TitanicDataset.csv   # Self-contained copy for part 2
│   ├── part1_python_numpy_quiz.ipynb
│   ├── part2_titanic_logistic_regression.ipynb
│   ├── part3_coding_exercises.ipynb
│   └── written_test.md          # Complete written Q&A, code snippets, and LeetCode notes
└── README.md
```

## Highlights

- **Python Basics (`python_basics/`)**: Self-contained scripts. Both `csv_avg.py` and `word_freq.py` resolve their data files relative to `__file__`, so they can be executed from any working directory:
  ```bash
  python python_basics/csv_avg.py
  python python_basics/word_freq.py
  ```
- **NumPy (`numpy/`)**: Hands-on array manipulation plus manual implementations of Euclidean distance, normalization, and cosine similarity.
- **Assessment (`assessment/`)**:
  - **Part 1**: Python/NumPy/pandas fundamentals and exception handling.
  - **Part 2**: End-to-end Titanic survival preprocessing + `LogisticRegression` baseline (stratified 80/20 split, `StandardScaler`).
  - **Part 3**: `column_means` / `row_means`, zero-safe `cosine_similarity`, and `top_words`.
  - **`written_test.md`**: Consolidated written review covering supervised vs. unsupervised learning, overfitting, target leakage, and LeetCode 136 & 169 solutions.

**Requirements:** Python 3.x, `numpy`, `pandas`, `scikit-learn`, `jupyter`.
