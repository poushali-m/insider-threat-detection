# Behavioural Risk Scoring Model for Insider Threat Detection in Healthcare

A fully deployed machine learning application built in Python to detect anomalous employee behaviour and classify insider threat risk in real time. Developed as a First Class final year dissertation project at the University of West London, targeting the private healthcare sector.

The project delivers a complete end-to-end ML lifecycle — from synthetic data generation through preprocessing, model training, evaluation, and a live interactive Streamlit dashboard with manual input, batch CSV upload, and risk analytics visualisation.

---

## Live Dashboard Preview

![Dashboard Manual Input](screenshots/step%209%209.1-website%20dashboard.png)

![Risk Analytics Bar Chart](screenshots/sample%204%20newplot.png)

![Predicted Risk Levels](screenshots/sample%204%20valid%20manual.png)

![Prediction Download](screenshots/sample%204%20prediction%20download.png)

---

## Project Summary

> I developed a full machine learning pipeline for insider threat detection in healthcare. I generated synthetic behavioural data, preprocessed it using encoding and scaling, and trained a Random Forest model to classify users into risk categories. I evaluated the model using classification metrics and confusion matrix, and improved interpretability using feature importance analysis. Finally, I deployed the model using a Streamlit dashboard supporting real-time and batch predictions with validation and analytics visualisation.

---

## Model Performance

The trained Random Forest classifier achieved an overall accuracy of **83%** on the test dataset.

```
Classification Report:

              precision    recall  f1-score   support

         Low       0.89      0.62      0.73        13
      Medium       0.80      0.97      0.88        38
        High       1.00      0.56      0.71         9

    accuracy                           0.83        60
   macro avg       0.90      0.71      0.77        60
weighted avg       0.85      0.83      0.82        60

Confusion Matrix:
[[ 8  5  0]
 [ 1 37  0]
 [ 0  4  5]]
```

The model performs particularly well in identifying Medium-risk users. Performance on High-risk users is comparatively lower due to class imbalance and overlapping feature patterns.

**Key result:** 100% precision on High-risk classifications — every user flagged as High risk was a true positive with zero false positives in that category.

---

## Feature Importance

![Feature Importance Chart](screenshots/step%206%20feature_importance.png)

| Feature | Importance |
|---------|-----------|
| Failed_Logins | ~36.5% |
| File_Downloads | ~18.4% |
| Off_Hours_Access | ~17.9% |
| Stress_Level | ~11.7% |
| Access_Count | ~11.1% |
| Role features | ~4.0% |

Security behaviour matters more than job role — the model learned that what an employee does, not who they are, is the stronger risk signal.

---

## Tech Stack

- **Python 3.11**
- **pandas** — data manipulation and feature engineering
- **NumPy** — numerical operations and reproducibility
- **scikit-learn** — MinMaxScaler, RandomForestClassifier, train_test_split, classification metrics
- **Streamlit** — interactive three-tab dashboard
- **matplotlib / plotly** — feature importance, confusion matrix, and analytics visualisations
- **joblib** — model serialisation and persistence

---

## Project Structure

```
Behavioural_Risk_Scoring_Model/
├── data/
│   ├── raw/
│   │   └── synthetic_insider_data.csv
│   └── processed/
│       └── processed_insider_data.csv
├── results/
│   ├── random_forest_model.joblib
│   ├── feature_names.json
│   ├── confusion_matrix.png
│   └── feature_importance.png
├── screenshots/
├── data_generation.py
├── preprocessing.py
├── model_training.py
├── evaluation.py
├── app.py
└── requirements.txt
```

---

## Complete Pipeline

### Step 1 — Environment Setup

Created an isolated virtual environment to avoid dependency conflicts and ensure reproducibility.

- Verified Python 3.11
- Installed: pandas, numpy, scikit-learn, matplotlib, joblib

![Environment Setup](screenshots/step%201%20venv%20activated%20in%20terminal.png)

![Dependencies Verified](screenshots/step%202%20check%20pip.%20check%20python%2C%20.png)

---

### Step 2 — Data Generation (`data_generation.py`)

Generated 300 synthetic healthcare employee profiles simulating real-world insider behaviour. A rule-based risk formula was used to create labelled ground truth data.

**Features created:**
- Access_Count, Off_Hours_Access, Failed_Logins, File_Downloads, Stress_Level, Job_Role

**Risk Formula:**
```
Risk_Score = 0.4 * Failed_Logins
           + 0.3 * Off_Hours_Access
           + 0.2 * File_Downloads
           + 0.1 * Stress_Level
```

Risk categorised into: **Low / Medium / High**

![Data Generation Code](screenshots/step%203%20data%20generate%201.1.png)

![Data Generation Step 2](screenshots/step%203.%201.2.png)

![Data Generation Result](screenshots/Step3%201.3result.png)

---

### Step 3 — Preprocessing (`preprocessing.py`)

Prepared data for model training through two key operations:

1. **One-hot encoding** — Job_Role converted to: Role_Admin, Role_Doctor, Role_Nurse, Role_Technician, Role_Clerk
2. **Normalisation** — MinMaxScaler scales all numeric features to range [0, 1]

![Preprocessing Code](screenshots/Step%204%20-%20preprocessing%20code.png)

![Preprocessing Result](screenshots/Step%204-%20result%20preprocessing%20.png)

---

### Step 4 — Model Training (`model_training.py`)

Trained a Random Forest classifier on the processed dataset.

**Steps:**
1. Load processed data
2. Split: Train 80% / Test 20%
3. Encode labels: Low=0, Medium=1, High=2
4. Train RandomForestClassifier
5. Generate classification report and confusion matrix
6. Save model and feature names

**Why Random Forest?**
- Ensemble of decision trees — reduces overfitting
- Handles tabular data well
- Provides built-in feature importance

![Model Training Code](screenshots/step%205%20%20model%20training5.1.png)

![Model Evaluation Code](screenshots/step%205%20model%20traing%205.2.png)

![Model Results](screenshots/step%205.result%205.3.png)

---

### Step 5 — Model Evaluation (`evaluation.py`)

A dedicated evaluation script reloads the saved model, regenerates predictions, and saves visualisation outputs.

**Outputs saved:**
- `results/confusion_matrix.png`
- `results/feature_importance.png`

![Evaluation Code](screenshots/step%206.6.1Evaluation%20script%20code.png)

![Evaluation Result](screenshots/step%206.3%20evaluation%20result.png)

![Confusion Matrix](screenshots/step%206%20confusion_matrix.png)

![Evaluation Screenshot](screenshots/step%206%202nd%20ss%20evaluation%20.png)

---

### Step 6 — Feature Importance Analysis

Random Forest calculates feature importance as each feature's contribution to decision splits. The chart confirms security behavioural indicators matter far more than job role.

![Feature Importance](screenshots/step%206%20feature_importance.png)

---

### Step 7 — Streamlit Installation & Launch

Streamlit installed and dashboard launched locally.

![Streamlit Install](screenshots/step%207%208.6%20pip%20install%20streamlit.png)

![Streamlit Launch](screenshots/step%208.7%20Streamlit%20app.png)

---

### Step 8 — Streamlit Dashboard (`app.py`)

A three-tab interactive web application built for non-technical security analysts.

![App Code Setup](screenshots/app.%20p%20y%208.0.png)

![App Code Tab 1](screenshots/app%2C%20py%208.1.png)

![App Code Tab 2](screenshots/app%2Cpy%208.2.png)

![App Code Tab 3](screenshots/app.py%208.3.png)

![App Code Tab 4](screenshots/app%2Cpy%208.4.png)

![App Code Tab 5](screenshots/app%2Cpy%208.5.png)

---

### Step 9 — Live Dashboard

**Tab 1 — Manual Input**

Enter individual employee data and receive an instant risk prediction.

![Dashboard Manual Input](screenshots/step%209%209.1-website%20dashboard.png)

**Tab 2 — Batch Upload**

Upload a CSV of multiple employees and download predictions.

**Tab 3 — Analytics**

Visualise risk distribution across the workforce.

![Risk Distribution Pie Chart](screenshots/sample%201%20risk_distribution-2.png%20pie%209.7.png)

![Risk Distribution Chart](screenshots/sample%204%20risk_distribution-3.png)

**Validation Examples:**

![Invalid Batch Upload](screenshots/sample%202%20-%20invalid%20batch%20upload%20-%20bad%20values.png)

![Invalid Missing Columns](screenshots/sample%203%20.%20invalid%20missing%20columns.png)

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/poushali-m/insider-threat-detection
cd insider-threat-detection
```

### 2. Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the pipeline in order
```bash
python data_generation.py       # Step 1: Generate synthetic data
python preprocessing.py         # Step 2: Preprocess and normalise
python model_training.py        # Step 3: Train and evaluate model
python evaluation.py            # Step 4: Generate evaluation charts
streamlit run app.py            # Step 5: Launch dashboard
```

### 5. Open the dashboard
Navigate to `http://localhost:8501` in your browser.

---

## Requirements

```
pandas
numpy
scikit-learn
streamlit
matplotlib
plotly
joblib
```

---

## Limitations

- The dataset is synthetic and may not fully capture the complexity of real-world insider behaviour
- The model shows lower recall for High-risk users, which is critical in security-sensitive environments
- Feature relationships are based on a predefined risk formula, which may introduce bias
- The system does not incorporate temporal or sequential user behaviour

---

## Future Work

- Incorporate real-world behavioural datasets to improve model realism and robustness
- Apply SHAP (SHapley Additive Explanations) for better individual prediction interpretability
- Enhance the model with time-series analysis to capture behavioural trends over time
- Address class imbalance using SMOTE or class weighting to improve High-risk detection
- Deploy as a scalable web service or API for integration into real-world healthcare security systems

---

## Conclusion

This project demonstrates the design and implementation of a complete machine learning pipeline for insider threat detection in private healthcare. From synthetic data generation to model deployment via an interactive dashboard, the system highlights how behavioural and cybersecurity indicators can be leveraged to identify potential risks. While the current model achieves promising results, further enhancements using real-world data and advanced techniques could significantly improve its effectiveness in practical applications.

---

## Author

**Poushali Majumder**
BSc (Hons) Cyber Security — First Class Honours
University of West London, 2026

- Portfolio: [poushali-m.github.io](https://poushali-m.github.io)
- LinkedIn: [linkedin.com/in/poushali23](https://linkedin.com/in/poushali23)
- GitHub: [github.com/poushali-m](https://github.com/poushali-m)
