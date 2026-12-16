
# Financial Fraud Detection & Transaction Intelligence

An end-to-end machine learning and data analytics project that identifies potentially fraudulent credit card transactions using Python, SQL, PostgreSQL, and machine learning.

## Project Overview

This project explores anonymized credit card transactions, performs exploratory data analysis, preprocesses the data, trains multiple classification models, and evaluates their ability to detect fraudulent transactions.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- XGBoost
- PostgreSQL and SQL
- Jupyter Notebook
- Tableau

## Project Workflow

1. Data exploration and cleaning
2. Advanced exploratory data analysis
3. Data preprocessing and feature scaling
4. Model training using Logistic Regression, Random Forest, and XGBoost
5. Model evaluation and threshold optimization
6. Final Random Forest model selection

## Final Model Performance

The selected Random Forest model was evaluated on a held-out test set of 56,962 transactions using a classification threshold of 0.40.

| Metric | Result |
|---|---:|
| Accuracy | 99.95% |
| Precision | 88.04% |
| Recall | 82.65% |
| F1 Score | 85.26% |
| ROC-AUC | 95.73% |
| PR-AUC | 86.26% |

### Confusion Matrix

| | Predicted Legitimate | Predicted Fraud |
|---|---:|---:|
| Actual Legitimate | 56,853 | 11 |
| Actual Fraud | 17 | 81 |

## Repository Structure

- `notebooks/` – Data exploration, preprocessing, training and evaluation notebooks.
- `src/` – Python source code.
- `sql/` – SQL queries and analysis.
- `models/` – Trained machine learning models.
- `data/processed/` – Processed model-ready data.
- `reports/` – Evaluation metrics, predictions and reports.

## Dataset

Dataset: ULB Credit Card Fraud Detection Dataset.

Source: [Kaggle – Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

The original dataset is not included in this repository. Download it from Kaggle and place `creditcard.csv` inside `data/raw/`.

## Running the Project

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Download the dataset from Kaggle.
5. Configure your local PostgreSQL connection using a private `.env` file.
6. Run the Jupyter notebooks in numerical order.

## Important Notes

- This project uses historical, anonymized transaction data and is intended for educational and portfolio purposes.
- It is not a live banking fraud detection system.
- The dataset's `Time` field represents elapsed seconds, not actual clock time.
- Transaction amounts are shown in the dataset's original unspecified currency.

## Author

Created as a Data Analytics and Machine Learning portfolio project.
