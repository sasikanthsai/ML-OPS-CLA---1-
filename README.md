
# Student Skill Gap Prediction - MLOps Project

## 1. Project Objective

This project predicts the skill gap level of fourth-year students
using academic performance, technical skills, communication skills,
projects, certifications, internships, and mock interview information.

The target variable is:

Skill_Gap_Level

Possible classes:

- Critical
- High
- Moderate
- Low

## 2. Dataset

Number of records: 1000

Target variable: Skill_Gap_Level

The dataset contains student registration numbers beginning from
231FA04001.

## 3. Data Preprocessing

The preprocessing pipeline includes:

- Missing value detection
- Missing value imputation
- Duplicate detection
- Numerical feature processing
- Categorical feature encoding
- Numerical feature scaling
- Train-test splitting

## 4. Feature Engineering

Relevant student attributes are processed to support skill-gap prediction.

## 5. Machine Learning Models

The following models were compared:

- Logistic Regression
- Random Forest
- Gradient Boosting

The best-performing model was selected using actual evaluation results.

Selected model:

Logistic Regression

## 6. Model Validation

The project uses:

- Stratified train-test split
- 5-fold cross-validation
- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix
- Feature importance

## 7. Feature Store

Feast was used as the feature-store component.

Feast project:

skill_gap

Entity:

student

Feature View:

student_skill_features

## 8. Model Serialization

The final production model is stored using Joblib.

Model:

skill_gap_production_model.joblib

## 9. Prediction

The system supports:

- Individual student prediction
- Prediction probability
- Batch prediction
- 1000-student prediction analysis

## 10. Monitoring

The project includes:

- Prediction distribution monitoring
- Prediction confidence monitoring
- Data drift monitoring
- Actual vs predicted distribution comparison

## 11. Project Architecture

Raw Data
    |
    v
Data Validation
    |
    v
Preprocessing
    |
    v
Feature Engineering
    |
    v
Feature Store (Feast)
    |
    v
Model Training
    |
    v
Model Evaluation
    |
    v
Best Model Selection
    |
    v
Model Serialization
    |
    v
Prediction
    |
    v
Monitoring

## 12. Reproducibility

The project contains:

- requirements.txt
- MLOps metadata
- Feast configuration
- Feature definitions
- Production model
- Prediction results
- Monitoring results

