# 🚀 Customer Churn Prediction & Retention System

## 📌 Project Overview

Customer Churn Prediction is a Machine Learning based system that predicts whether a customer is likely to leave a service or continue using it.

This project helps businesses identify high-risk customers and take preventive retention actions.

**Domain:** Telecom / Banking / SaaS

---

# 🎯 Objective

The goal of this project is to:

- Predict customer churn
- Identify important churn factors
- Calculate churn probability
- Provide business recommendations for customer retention

---

# ✨ Features

✅ Data Cleaning  
✅ Exploratory Data Analysis (EDA)  
✅ Feature Engineering  
✅ Feature Selection  
✅ Multiple Machine Learning Models  
✅ Model Comparison  
✅ Hyperparameter Tuning  
✅ Model Evaluation  
✅ Feature Importance Analysis  
✅ Streamlit Deployment  
✅ Churn Risk Prediction  
✅ Business Insights  

---

# 📂 Project Structure

```
Customer-Churn-Prediction/

│
├── app.py
│
├── model/
│   ├── xgb_churn_model.pkl
│   └── features.pkl
│
├── data/
│   └── customer_churn.csv
│
├── notebooks/
│   ├── data_cleaning.ipynb
│   ├── EDA.ipynb
│   ├── model_training.ipynb
│
├── requirements.txt
└── README.md
```

---

# 🛠️ Technologies Used

## Programming

- Python

## Data Processing

- Pandas
- NumPy

## Visualization

- Matplotlib
- Seaborn

## Machine Learning

- Scikit-learn
- XGBoost

## Deployment

- Streamlit

---

# 📊 Machine Learning Workflow

## 1. Data Collection

Dataset contains:

- Customer demographics
- Service usage
- Billing information
- Contract details
- Payment information
- Churn status


Target:

```
Churn
```

---

# 2. Data Cleaning

Performed:

- Missing value handling
- Duplicate removal
- Data type conversion
- Outlier detection

Methods:

- IQR method
- Z-score

---

# 3. Exploratory Data Analysis

Analyzed:

- Customer distribution
- Churn percentage
- Contract impact
- Monthly charges
- Tenure relationship

Example insights:

- New customers have higher churn probability
- Month-to-month contracts churn more
- Higher charges increase churn risk

---

# 4. Feature Engineering

Created new features:

### Average Spend

```
AverageSpend =
TotalCharges / Tenure
```

### Tenure Group

Categories:

- New Customer
- Regular Customer
- Loyal Customer


### Service Score

Combined customer services:

- Internet
- Security
- Backup
- Support

---

# 5. Data Preprocessing

Techniques:

## Encoding

Categorical features converted using:

- One Hot Encoding

## Scaling

Used:

- StandardScaler

---

# 6. Machine Learning Models

Trained models:

| Model |
|---|
| Logistic Regression |
| Decision Tree |
| Random Forest |
| XGBoost |
| KNN |
| SVM |

---

# 7. Model Evaluation

Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix


Focus:

Recall and F1-score because churn prediction requires identifying customers who may leave.

---

# 8. Hyperparameter Tuning

Used:

- GridSearchCV


Optimized parameters:

- Number of estimators
- Maximum depth
- Learning rate

---

# 9. Model Explainability

Feature importance analysis identified main churn reasons:

Top factors:

1. Contract Type
2. Internet Service
3. Monthly Charges
4. Tenure
5. Payment Method

---

# 🚀 Deployment

The trained XGBoost model is deployed using Streamlit.

The application provides:

- Customer input form
- Churn prediction
- Churn probability
- Retention suggestions


---

# ▶️ Run Project Locally


## Install dependencies

```bash
pip install -r requirements.txt
```


## Run Streamlit

```bash
streamlit run app.py
```


Open:

```
http://localhost:8501
```

---

# 📌 Example Prediction

Input:

```
Tenure: 5 months
Monthly Charges: 80
Total Charges: 400
Contract: Month-to-month
Internet: DSL
```

Output:

```
⚠️ Customer is likely to Churn

Churn Probability: 78%
```

Recommendation:

```
- Offer discount
- Improve support
- Provide loyalty benefits
```

---

# 📈 Business Impact

This system helps companies:

- Reduce customer loss
- Improve retention strategy
- Identify high-risk customers early
- Increase customer lifetime value

---

# 👨‍💻 Author

Akash V S

Machine Learning | Data Science Project
