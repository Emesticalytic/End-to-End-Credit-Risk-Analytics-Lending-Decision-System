# End-to-End Credit Risk Analytics and Lending Decision System

![Project Banner](outputs/reports/figures/project_banner.png)

![Project Banner](outputs/reports/figures/project_banner.png)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![XGBoost](https://img.shields.io/badge/XGBoost-Machine%20Learning-green)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-teal)
![Azure ML](https://img.shields.io/badge/Azure-ML%20SDK%20v2-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# Project Overview

This project demonstrates an end-to-end machine learning solution for predicting customer credit default risk and supporting lending decisions using modern data science and machine learning engineering practices.

## Data Disclaimer

This project uses a synthetic credit risk dataset created for learning, portfolio demonstration, and model development purposes. The data does not contain real customer records, personally identifiable information, or confidential financial institution data.

The model outputs, lending decisions, expected loss calculations, and risk-based pricing examples are illustrative only. They should not be used for real lending, underwriting, compliance, or investment decisions without validation on approved production data, model governance review, and regulatory oversight.

The solution predicts the **Probability of Default (PD)** for loan applicants and translates predictions into practical lending decisions through:

- Probability of Default (PD)
- Exposure at Default (EAD)
- Expected Loss (EL)
- Risk Segmentation
- Lending Strategy
- Risk-Based Pricing
- Explainable AI (SHAP)
- REST API deployment using FastAPI
- Azure Machine Learning SDK v2 integration

The project mirrors a real-world fintech credit risk workflow from data preparation through model deployment.

---

# Business Problem

Financial institutions need to estimate the likelihood that a customer will default before approving a loan.

Poor lending decisions increase:

- Credit losses
- Default rates
- Regulatory capital requirements
- Operational costs

This project develops a machine learning solution capable of supporting lenders with transparent, data-driven credit decisions.

---

# Project Objectives

The objectives of this project were to:

- Build an end-to-end credit risk prediction pipeline.
- Compare multiple machine learning algorithms.
- Explain model predictions using SHAP.
- Estimate Probability of Default (PD), Exposure at Default (EAD) and Expected Loss (EL).
- Support lending decisions through risk-based pricing.
- Deploy the trained model using FastAPI.
- Prepare the solution for Azure Machine Learning deployment.

---

# Key Features

- End-to-end machine learning workflow
- Credit risk prediction using XGBoost
- Explainable AI with SHAP
- Probability of Default modelling
- Expected Loss estimation
- Lending strategy optimisation
- Risk-based pricing
- FastAPI REST API
- Azure Machine Learning SDK v2

---

# Project Architecture

```
Raw Customer Data
        │
        ▼
Data Quality Assessment
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Engineering
        │
        ▼
Data Preprocessing
        │
        ▼
Machine Learning Models
(Logistic Regression
Random Forest
XGBoost)
        │
        ▼
Model Evaluation
        │
        ▼
SHAP Explainability
        │
        ▼
Probability of Default (PD)
        │
        ▼
Exposure at Default (EAD)
        │
        ▼
Expected Loss (PD × LGD × EAD)
        │
        ▼
Lending Strategy
        │
        ▼
Risk-Based Pricing
        │
        ▼
FastAPI REST API
        │
        ▼
Azure Machine Learning SDK v2
```

---

# Project Structure

```
Fintech_Credit_Risk_Project/

├── api/
│   ├── main.py
│   ├── predict.py
│   ├── schemas.py
│   ├── utils.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── deployment/
│   ├── score.py
│   └── conda.yml
│
├── notebooks/
├── models/
├── outputs/
├── reports/
├── data/
└── README.md
```

---

# Technologies

### Programming

- Python

### Data Analysis

- Pandas
- NumPy

### Machine Learning

- Scikit-learn
- XGBoost

### Explainable AI

- SHAP

### Visualisation

- Matplotlib
- Seaborn

### API Development

- FastAPI
- Pydantic

### Cloud

- Azure Machine Learning SDK v2

### Version Control

- Git
- GitHub

---

# Machine Learning Workflow

The project compares three supervised learning algorithms:

- Logistic Regression
- Random Forest
- XGBoost

The best-performing model was selected using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

---

# Explainable AI

Model predictions are interpreted using SHAP.

SHAP identifies the contribution of each feature to the final prediction, supporting transparent lending decisions, explainability and responsible AI.

---

# Business Analytics

The project extends beyond prediction by implementing:

- Probability of Default (PD)
- Exposure at Default (EAD)
- Loss Given Default (LGD)
- Expected Loss (EL)
- Risk Segmentation
- Lending Strategy
- Risk-Based Pricing

---

# Business Impact

The solution enables lenders to:

- Reduce default risk through early identification of high-risk borrowers.
- Improve lending consistency using data-driven decision rules.
- Estimate expected financial losses before loan approval.
- Support transparent credit decisions using Explainable AI.
- Improve operational efficiency through API-based prediction services.

---

# FastAPI Deployment

The trained XGBoost model is exposed through a REST API.

### API Architecture

```
Client
   │
   ▼
FastAPI
   │
   ▼
Preprocessor
   │
   ▼
XGBoost Model
   │
   ▼
Business Rules
   │
   ▼
JSON Response
```

### Example Response

```json
{
  "probability_of_default": 0.0627,
  "pd_percentage": 6.27,
  "risk_band": "Low Risk",
  "lending_decision": "Approve",
  "recommended_interest_rate": 5.5
}
```

---

# Azure Machine Learning

The project demonstrates deployment preparation using Azure Machine Learning SDK v2.

Completed activities include:

- Workspace authentication
- Model registration
- Environment registration
- Inference configuration (`score.py`)
- Deployment environment (`conda.yml`)

A managed online endpoint deployment was attempted as part of the deployment workflow. Endpoint creation was not completed due to an Azure subscription infrastructure configuration issue rather than a model implementation issue.

---

# Model Performance and Results

## ROC Curve

![ROC Curve](outputs/reports/figures/roc_curve.png)

## Confusion Matrix

![Confusion Matrix](outputs/reports/figures/confusion_matrix.png)

## SHAP Feature Importance

![SHAP Feature Importance](outputs/reports/figures/shap_bar_plot.png)

## SHAP Summary Plot

![SHAP Summary Plot](outputs/reports/figures/shap_summary_plot.png)

## Probability of Default Distribution

![Probability of Default](outputs/reports/figures/pd_distribution.png)

## Expected Loss by Risk Band

![Expected Loss](outputs/reports/figures/expected_loss_by_risk_band.png)

## Top 20 Customers by Expected Loss

![Top 20 Expected Loss](outputs/reports/figures/top20_expected_loss.png)

---

# Skills Demonstrated

| Area | Skills |
|------|--------|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Explainable AI | SHAP |
| Financial Analytics | PD, EAD, LGD, Expected Loss |
| API Development | FastAPI, REST API, Pydantic |
| Cloud | Azure Machine Learning SDK v2 |
| Visualisation | Matplotlib, Seaborn |
| Version Control | Git, GitHub |

---

# Future Improvements

- Containerise the API using Docker.
- Track experiments with MLflow.
- Implement CI/CD for automated deployment.
- Deploy a managed online endpoint in Azure Machine Learning.
- Introduce model monitoring and drift detection.
- Automate periodic model retraining.

---

# Author

**Emem Akpan**

**Economist | Data Scientist | Machine Learning Engineer | Business Analyst**

Specialising in Credit Risk Analytics, Machine Learning, Financial Modelling, Explainable AI and Business Analytics.
