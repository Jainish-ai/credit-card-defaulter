# credit-card-defaulter

## Project Overview

  This project predicts whether a customer is likely to default on their credit card payment using machine learning techniques. It helps financial institutions identify       high-risk customers and take preventive measures.

## Features
    Predicts credit card default based on customer data.
    Interactive input form for testing predictions.
    Built with Python and popular ML libraries.
    Can be extended for real-world financial applications.
  


## Dataset
    The dataset contains features such as:
    Age, Sex, Marital Status, Education
    Credit Limit, Payment History, Bill Amounts 
    Target variable: Default Payment (Yes/No)
    The dataset used is publicly available and preprocessed for modeling.

    
# Technologies Used

## Python
      Pandas & NumPy (Data manipulation)
      Scikit-learn (Machine learning)
      Streamlit (Web interface for user input)
      Joblib / Pickle (Model saving & loading)

## Algorithms Used
  1. Logistic Regression
  Predicts probability of default using the logistic function.
  Simple, interpretable, and fast.
  Good baseline model for comparison.

2. Decision Tree Classifier
Splits the dataset into branches based on feature thresholds.
Easy to interpret; shows decision rules behind predictions.
Can overfit if not pruned.

4. Random Forest
Ensemble of multiple decision trees (bagging).
Reduces overfitting, robust, and high accuracy.
Less interpretable than a single tree.

5. XGBoost (Extreme Gradient Boosting)
Sequentially builds trees, each correcting previous errors.
Handles complex patterns with high performance.
Includes regularization to reduce overfitting.

6. Support Vector Machine (SVM)
Finds optimal boundary (hyperplane) separating default vs non-default.
Effective in high-dimensional spaces, robust to outliers.
Slower on large datasets.

7. K-Nearest Neighbors (KNN)
Classifies based on similarity to nearby points.
Simple and non-parametric, no training required.
Sensitive to irrelevant features and slow on large datasets.
Model Evaluation
Accuracy: % of correct predictions
Precision: Correctly predicted defaults / Total predicted defaults
Recall: Correctly predicted defaults / Total actual defaults
F1-Score: Harmonic mean of precision and recall
ROC-AUC: Measures separability of classes


Installation

1)Clone the repository:

    git clone https://github.com/Jainish-ai/credit-card-defaulter.git
    cd credit-card-defaulter


2)Create a virtual environment and activate it:

    python -m venv venv
    venv\Scripts\activate   # Windows
    source venv/bin/activate  # macOS/Linux


3)Install dependencies:

    pip install -r requirements.txt

4)How to Run
Run the Streamlit app:

    streamlit run app.py


Open the URL shown in your browser to interact with the prediction interface.

Usage

1)Enter customer details such as age, sex, credit history, and payment history.

2)Click Predict to see whether the customer is likely to default.
