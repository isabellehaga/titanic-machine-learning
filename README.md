# Titanic - Machine Learning from Disaster

## Project Overview

This project explores the Titanic: Machine Learning from Disaster competition from Kaggle. The objective is to develop machine learning models to predict whether a passenger survived the Titanic shipwreck based on passenger characteristics.

The project covers the main stages of a machine learning workflow, including exploratory data analysis, data preprocessing, feature engineering, model training, evaluation, and prediction.

## Dataset

The dataset was obtained from the [Kaggle Titanic Competition](https://www.kaggle.com/competitions/titanic).

It contains information about Titanic passengers, such as:

- Passenger class
- Sex
- Age
- Number of siblings and spouses aboard
- Number of parents and children aboard
- Ticket fare
- Cabin information
- Port of embarkation

The original dataset is divided into:
- Training set: 891 passengers, including survival information.
- Test set: 418 passengers, without survival information.

## Technologies and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- CatBoost
- Kaggle API

## Project Workflow

### 1. Data Acquisition via Kaggle API

The dataset was obtained programmatically using the Kaggle API through the `kagglehub` Python library.

Instead of manually downloading the files from the competition website, the dataset was retrieved directly into the project environment using Python.

The following files were downloaded:

- `train.csv`: 891 passenger records with survival information.
- `test.csv`: 418 passenger records without survival information.
- `gender_submission.csv`: Kaggle's example submission file.

This approach made the data acquisition process reproducible and integrated it into the project workflow.

### 2. Exploratory Data Analysis (EDA)

The initial analysis focused on understanding the dataset, examining variable distributions, identifying missing values, and investigating relationships between passenger characteristics and survival.

### 3. Exploratory Data Analysis (EDA)

The initial analysis focused on understanding the dataset, examining variable distributions, identifying missing values, and investigating relationships between passenger characteristics and survival.

### 4. Data Preprocessing

The preprocessing stage included:

- Handling missing values.
- Removing unnecessary columns.
- Encoding categorical variables.
- Ensuring consistent features between training and test datasets.

### 5. Feature Engineering

New features were created to improve the predictive power of the models:

- `FamilySize`: total number of family members aboard, including the passenger.
- `HasCabin`: indicates whether cabin information was available.
- `Title`: passenger title extracted from their name, with less frequent titles grouped into a single category.
- `IsAlone`: indicates whether the passenger was traveling alone.

The final dataset contained 15 features.

### 6. Model Training and Evaluation

Four classification algorithms were trained and evaluated:

- Logistic Regression
- Decision Tree
- Random Forest
- CatBoost

The dataset was divided into training and validation sets to compare model performance.

#### Validation Results

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| CatBoost | 0.816 | 0.810 | 0.681 | 0.740 |
| Logistic Regression | 0.810 | 0.778 | 0.710 | 0.742 |
| Random Forest | 0.810 | 0.787 | 0.696 | 0.738 |
| Decision Tree | 0.777 | 0.796 | 0.565 | 0.661 |

CatBoost achieved the highest validation accuracy (81.6%) and was selected for the final training stage. Logistic Regression achieved a slightly higher F1-score (0.742).

### 7. Final Model and Predictions

The final CatBoost model was trained using all 891 records from the training dataset, including the observations previously reserved for validation.

The model was then used to predict survival for the 418 passengers in the test dataset.

### 8. Kaggle Submission

The predictions were exported to `submission.csv`, following the format required by the competition.

**Kaggle result:**

| Metric | Result |
|---|---:|
| Validation Accuracy | 81.6% |
| Kaggle Score | 0.77033 |
| Leaderboard Position | 55 / 500 |

The submission achieved an accuracy score of 77.03% on the Kaggle leaderboard at the time of submission.

## Project Structure

```text
titanic-machine-learning/
│
├── data/
│   ├── train.csv
│   └── test.csv
│
├── notebooks/
│   └── [notebook name]
│
├── submissions/
│   └── submission.csv
│
├── download_data.py
├── requirements.txt
└── README.md
```

## Conclusion

This project provided practical experience with the end-to-end machine learning workflow, from data exploration and preprocessing to model evaluation and submission to a real-world competition.

The comparison of different algorithms highlighted the importance of evaluating models through multiple metrics rather than relying on accuracy alone.

**Competition:** [Titanic - Machine Learning from Disaster](https://www.kaggle.com/competitions/titanic)