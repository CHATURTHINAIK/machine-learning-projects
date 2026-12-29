### Part 1

1.  What are the shapes of  sum(axis=0)  and  sum(axis=1)  for a  (4,5)  array?  And of  sum(axis=2)  for a  (2,3,4)  array?

       ```
       Answer:
       (4,5)
       sum(axis=0) (5,)
       sum(axis=1) (4,)

       (2,3,4)
       sum(axis=2) (2,3)
       ```

2.  Which exception does each raise:  int("abc")  , a missing dict key, open("nope.txt")  ? 
       ```
       Answer:
       int("abc") - ValueError
       a missing dict key - KeyError
       open("nope.txt")  - FileNotFoundError
       ```

3.  Rewrite as a comprehension:
       ```
       result = [len(w) for w in words if w.startswith("a)]
       ```
4.  What does this print, and why? 
       ```
       Answer:
       print (f( 1 )) - [1]
       print (f( 2 )) - [1, 2]

       Because defaults are created once and the same copy is modified everytime
       ```
5.  When would you use a set instead of a dict? Why is  x in my_set faster than x in my_list? 
       ```
       Answer:
       Use set for uniques values and dict for key-value pairs.
       A set stores items in a hash table, so x in my_set jumps almost straight to the item. A list checks items one by one, so it takes n steps. That’s exactly why your 217 solution timed out earlier.
       ```
6.  What’s the difference between  loc  and  iloc  , including  how each treats the end of a slice?
       ```
       Answer:
       loc uses column and index names and includes the end of the slice
       iloc works on index numbers and excludes the end of the slice
       ```
7.  How do you count missing values per column in pandas, and how do you keep rows where Age is over 30?
       ```
       Answer:
       Missing vals per column - df.isnull().sum()
       Rows age over 30 - df1 = df[df['Age'] > 30]
       ```
8.  What does  np.nan == np.nan  return, and how should  you test for nan? 
       ```
       Answer:
       It returns false because nan equals nothing including itself.
       isnan() is used to check for nan
       ```
9.  In your Calories experiment, why was the high accuracy meaningless? What does  stratify=y  do?
       ```
       Answer:

       Meaningless because it directly mapped the intensity with calories column and predicted using calories column alone instead of learning and predicting based on entire data. It was a target leakage.

       Stratify makes sure that every category in present in the train/test data in the same propotion as it was present in the whole/training data
       ```
10.  In one sentence each: supervised vs unsupervised learning, and overfitting. 
       ```
       Answer:
       In supervised  learning, the training data has the labels that the model should predict(target column).
       In unsupervised learning, training data has no labels and model finds the underlying patterns in the data itself.
       In overfitting, model learns the training data by heart and performs well on it and then poor on new/test data.
       ```
---

### Part 2

1. Load the data. Print the shape and the missing values per column

```python
import pandas as pd
df = pd.read_csv('../data/TitanicDataset.csv')
df.head()
df.shape
```
```
(891, 12)
```

```python
df.isnull().sum()
```
```
PassengerId      0
Survived         0
Pclass           0
Name             0
Sex              0
Age            177
SibSp            0
Parch            0
Ticket           0
Fare             0
Cabin          687
Embarked         2
dtype: int64
```
2.  Fill missing  Age  with the median, then confirm none remain
```python
med = df.Age.median()
print(med)
df.fillna({'Age':med}, inplace=True)
df['Age'].isnull().sum()    # check
```
```
np.int64(0)
```
3.  Drop columns you shouldn’t use as features:  Name  ,  Ticket  ,  Cabin  and any ID column
```python
df.columns    # reference
df.drop(columns=['PassengerId','Name', 'Ticket', 'Cabin'], axis=0, inplace=True)
```
4.  One-hot encode  Sex  and  Embarked  (look up  pd.get_dummies  )
```python
df = pd.get_dummies(df, columns=['Sex', 'Embarked'], dtype=int)
```

5.  Do an 80/20 split, stratified by  Survived  , with a  fixed random seed
```python
X = df[['Pclass', 'Age', 'SibSp', 'Parch', 'Fare', 'Sex_female',
       'Sex_male', 'Embarked_C', 'Embarked_Q', 'Embarked_S']]
X.head()
y = df['Survived']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

6.  Train a logistic regression. Print accuracy, precision and recall on the test
set. 
```python
model = LogisticRegression()
model.fit(X_train_scaled, y_train)
predictions = model.predict(X_test)
print(classification_report(y_test, predictions, target_names=['Not Survvived (0)', 'Survived(1)']))
```
```
                   precision    recall  f1-score   support

Not Survvived (0)       0.63      0.98      0.77       110
      Survived(1)       0.75      0.09      0.16        69

         accuracy                           0.64       179
        macro avg       0.69      0.53      0.46       179
     weighted avg       0.68      0.64      0.53       179
```

7.  Add two comments: what leakage would look like in this dataset, and why you fitted the scaler or imputer on training data only. (If you didn’t scale, say why scaling wasn’t needed.)
```python
# If Survived was given in the training set as columns instead of target then it would look like leakage because model already has what it should predict.

# I scaled the training data so that if there are any big numbers present in the data, then they shouldn't take away all the importance. Hence it it important to bring everything in same range.
```
---

### Part 3
1.  column_means(M)  and  row_means(M)  for a 2D array, with shape asserts. Test with a  (3,4)  array

```python 
import numpy as np

def columns_mean(M):
    return M.mean(axis=0)

def rows_mean(M):
    return M.mean(axis=1)
M = np.arange(1,13, 1)

M = M.reshape((3,4))

assert np.isclose(columns_mean(M).shape, (4,))

assert np.isclose(rows_mean(M).shape, (3,))
```

2.  cosine_similarity(a, b)  from memory, with a zero-vector case
```python
def cosine_similarity(A, B):
    dot_product = np.dot(A,B)

    A_norm = np.linalg.norm(A)
    B_norm = np.linalg.norm(B)

    if np.all(np.isclose(A, 0)) or np.all(np.isclose(B, 0)):
        return 0

    cosine_sim = dot_product / (A_norm*B_norm)

    return cosine_sim
A = np.array([0, 0, 0])
B = np.array([45, 120, 160])

print(cosine_similarity(A, B))
```
```
0
```

3.  top_words(text, n)  : the n most common words, ignoring case and punctuation
```python
import re

def top_words(text, n):
    words = re.findall(r'\w+', text)

    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    for k, v in sorted(word_count.items(), key=lambda item: item[1], reverse=True)[:n]:
        print(k, v)

with open('../../sample.txt') as f:
    text = f.read().lower()

    top_words(text, 6)
```
```
the 2
cat 1
dog 1
```
---

### Part 4

* LeetCode 169, Majority Element
```python
def majorityElement(nums):
    count = {}
    for n in nums:
        if n in count:
            count[n] += 1
        else:
            count[n] = 1

    return max(count, key=count.get)
```

* LeetCode 136, Single Number

```python
def singleNumber(nums):
    count = {}
    for n in nums:
        if n in count:
            count[n] += 1
        else:
            count[n] = 1

    return list(count.keys())[list(count.values()).index(1)]
```

Both accepted without lookup. Used count() but later replaced due to time complexity.

---

### Part 5
1.  Why do we split data into train and test sets?
Train is used by the model to learn. But before we deployed our model for use, it is important to test it on similar of expected data. If we use all data for training we won't have any data for testing. Hence we split it into train and test sets.

2.  What is overfitting, and how would you notice it?
Overfitting is when the model learns the training data by heart. When it performs well on training data and generalizes poor to new data, it's a sign of overfitting.

3.  What is target leakage? Use your Calories example.
Target leakage is when your model is given certain columns which are directly related to the target column. Here the model predicts based on that related column instead of learning entire data. In calories examples, the intensity column was bulid on calories, so giving calories column in training lead the model to find the direct relationship between calories and intensity and it ignored the remaining columns.

* Transcriptions instead of vns