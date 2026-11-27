# Customer Churn Analysis and Prediction

An end-to-end data analytics and machine learning project that analyzes customer churn behaviour, identifies high-risk customer segments, and predicts the likelihood of customer attrition.

## Live Application

[Launch Customer Churn Prediction App](https://customer-churn-analysis-kyj89.streamlit.app/)

The application is deployed on Streamlit Community Cloud
and provides real-time customer churn predictions,
risk classification, and customer retention recommendations.

## 1. Project Overview

Customer churn is a major challenge for subscription-based businesses, particularly in the telecommunications industry.

This project uses data analytics and machine learning to:
- Analyze customer behaviour and churn patterns.
- Identify factors associated with customer attrition.
- Understand customer segments with higher churn rates.
- Build a machine learning model to predict customer churn.
- Categorize customers into Low, Medium, and High Risk.
- Provide actionable customer retention recommendations.
- Present insights through interactive Power BI dashboards.

## 2. Business Problem

Telecommunication companies need to understand why customers discontinue their services and identify customers who may leave in the future.

This project addresses questions such as:
- Which contract types have higher churn rates?
- How does customer tenure affect churn?
- Which payment methods are associated with higher churn?
- Does monthly billing influence customer attrition?
- Which customers are more likely to leave?
- What actions can businesses take to improve retention?

## 3. Dataset Information

- **Dataset:** IBM Telco Customer Churn
- **Publisher:** IBM
- **Records:** 7,043 customers
- **Features:** 21 columns
- **Format:** CSV

**Original Dataset Source:**

https://github.com/IBM/telco-customer-churn-on-icp4d

The dataset was validated and cleaned before analysis. Eleven blank `TotalCharges` values belonging to customers with zero tenure and no churn were handled by replacing them with zero.

Note: Dataset files are excluded from this GitHub repository. Download the original dataset from the IBM source above.

## 4. Technology Stack

| Category | Technologies |
|---|---|
| Data Validation | Microsoft Excel |
| Data Analysis | Python, Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | MySQL |
| Machine Learning | Scikit-learn |
| Model Deployment Interface | Streamlit |
| Business Intelligence | Power BI |
| Version Control | Git and GitHub |
| Cloud Deployment | Streamlit Community Cloud |
| Programming Language | Python 3.13 |

## 5. Project Workflow

1. Business Understanding
2. Dataset Collection
3. Data Validation and Cleaning using Excel
4. SQL Database Creation and Data Analysis
5. Exploratory Data Analysis using Python
6. Statistical Analysis and Visualization
7. Machine Learning Model Development
8. Model Evaluation and Threshold Selection
9. Customer Churn Prediction
10. Customer Risk Categorization
11. Streamlit Prediction Application
12. Power BI Dashboard Development
13. Git and GitHub Version Control
14. End-to-End System Testing
15. Streamlit Community Cloud Deployment
16. Live Application Testing and Public Access Verification

## 6. Key Analytical Findings

- Overall customer churn rate: **26.54%**
- Month-to-month contract churn rate: **42.71%**
- One-year contract churn rate: **11.27%**
- Two-year contract churn rate: **2.83%**
- Fiber optic customer churn rate: **41.89%**
- Electronic check payment churn rate: **45.29%**
- Senior citizen churn rate: **41.68%**

These findings highlight customer segments that may require additional retention efforts.

## 7. Machine Learning Model Performance

The model was evaluated on a separate holdout test dataset containing 1,057 records.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 75.88% |
| Precision | 53.48% |
| Recall | 68.57% |
| F1 Score | 60.09% |
| ROC-AUC | 0.8309 |
| Classification Threshold | 0.35 |

### Confusion Matrix

| | Predicted No | Predicted Yes |
|---|---:|---:|
| Actual No | 610 | 167 |
| Actual Yes | 88 | 192 |

The model identified 192 of the 280 actual churn cases in the test dataset.

**Important:** The above metrics represent independent holdout evaluation. Predictions generated for all 7,043 customers are used for dashboard analysis and are not independent model evaluation results.

## 8. Customer Risk Categorization

Customers are categorized according to their predicted churn probability:

- **Low Risk:** Probability below 40%
- **Medium Risk:** Probability from 40% to below 70%
- **High Risk:** Probability of 70% or above

The Streamlit application also provides customer retention suggestions based on prediction results and customer characteristics.

## 9. Power BI Dashboard

The Power BI report contains three analytical sections:

- Customer Churn Analytics Dashboard
- Churn Prediction and Customer Intelligence
- Machine Learning Model Performance

The dashboards provide customer KPIs, churn distribution, risk segmentation, customer-level prediction details, and model performance information.

## 10. Streamlit Application

The application allows users to enter customer information and receive:

- Churn probability
- Predicted churn status
- Customer risk category
- Suggested customer retention actions

### Run Locally

Clone the repository:

```bash
git clone https://github.com/parthbhoyar24-hub/customer-churn-analysis.git
```

Navigate to the project directory:

```bash
cd customer-churn-analysis
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

The application uses the saved model at `models/final_churn_model.pkl`.

## 11. Project Structure

```text
customer-churn-analysis/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── models/
│   └── final_churn_model.pkl
│
├── notebooks/
│   ├── 01_exploratory_data_analysis.ipynb
│   └── 02_customer_churn_prediction.ipynb
│
├── python/
│   ├── predict.py
│   └── export_predictions.py
│
├── sql/
│   └── SQL analysis scripts
│
└── powerbi/
    └── Customer-Churn-Analysis.pbix
```

Dataset files and intermediate Excel recovery workbooks are excluded from version control.

## 12. Future Improvements

- Explore further model optimization and probability calibration.
- Monitor prediction performance on new customer data.
- Integrate the prediction system with a live customer database.
- Automate data processing and model retraining.
- Implement real-time customer churn monitoring.

## 13. Disclaimer

This project is developed for educational and portfolio purposes using the IBM Telco Customer Churn dataset. Model predictions are estimates and should not be treated as guarantees of future customer behaviour.
