# Behavioural Risk Scoring Model for Insider Threat Detection in Healthcare

A fully deployed machine learning application built in Python to detect anomalous employee behaviour and classify insider threat risk in real time. Developed as a First Class final year dissertation project at the University of West London, targeting the private healthcare sector.

The project delivers a complete end-to-end ML lifecycle — from synthetic data generation through preprocessing, model training, evaluation, and a live interactive Streamlit dashboard with manual input, batch CSV upload, and risk analytics visualisation.

---

## Live Dashboard Preview

![Dashboard Manual Input](screenshots/step_9_9_1-website_dashboard.png)

![Batch Upload with Predictions](screenshots/9_3_upload_dashboard.png)

![Predicted Risk Levels](screenshots/9_5_upload_risk_level.png)

![Risk Analytics Bar Chart](screenshots/9_6_risk_analysis_bar_graph_.png)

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

The model performs particularly well in identifying Medium-risk users. Performance on High-risk users is comparatively lower due to class imbalance and overlapping feature patterns. Some High-risk cases are misclassified as Medium, suggesting the need for improved sensitivity in detecting critical insider threats.

**Key result:** 100% precision on High-risk classifications — every user flagged as High risk was a true positive, with zero false positives in that category.

---

## Feature Importance

The Random Forest model identified Failed Logins as the strongest predictor of insider threat behaviour — consistent with real-world security research.

![Feature Importance Chart](screenshots/step_6_feature_importance.png)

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

Created an isolated virtual environment to avoid dependency conflicts and ensure reproducibility — best practice in all ML projects.

- Verified Python 3.11
- Installed: pandas, numpy, scikit-learn, matplotlib, joblib

![Environment Setup](screenshots/step_1_venv_activated_in_terminal.png)

![Dependencies Verified](screenshots/step_2_check_pip__check_python__.png)

---

### Step 2 — Data Generation (`data_generation.py`)

Generated 300 synthetic healthcare employee profiles simulating real-world insider behaviour. A rule-based risk formula was used to create labelled ground truth data that the model later learns to replicate.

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

Saved to: `data/raw/synthetic_insider_data.csv`

![Data Generation Code](screenshots/step_3_data_generate_1_1.png)

![Data Generation Result](screenshots/Step3_1_3result.png)

---

### Step 3 — Preprocessing (`preprocessing.py`)

Prepared data for model training through two key operations:

1. **One-hot encoding** — Job_Role converted to: Role_Admin, Role_Doctor, Role_Nurse, Role_Technician, Role_Clerk
2. **Normalisation** — MinMaxScaler scales all numeric features to range [0, 1]

This ensures the model is not biased by feature scale and works correctly across all inputs.

Saved to: `data/processed/processed_insider_data.csv`

![Preprocessing Code](screenshots/Step_4_-_preprocessing_code.png)

![Preprocessing Result](screenshots/Step_4-_result_preprocessing_.png)

---

### Step 4 — Model Training (`model_training.py`)

Trained a Random Forest classifier on the processed dataset.

**Steps:**
1. Load processed data
2. Split: Train 80% / Test 20% (random_state=42 for reproducibility)
3. Encode labels: Low=0, Medium=1, High=2
4. Train RandomForestClassifier
5. Generate classification report and confusion matrix
6. Save model: `results/random_forest_model.joblib`
7. Save feature names: `results/feature_names.json`

**Why Random Forest?**
- Ensemble of decision trees — reduces overfitting
- Handles tabular data well
- Provides built-in feature importance

![Model Training Code](screenshots/step_5__model_training5_1.png)

![Model Evaluation Code](screenshots/step_5_model_traing_5_2.png)

![Model Results](screenshots/step_5_result_5_3.png)

---

### Step 5 — Model Evaluation (`evaluation.py`)

A dedicated evaluation script reloads the saved model, regenerates predictions on the test set, and saves visualisation outputs. This ensures reproducibility and independent evaluation — important in real ML pipelines.

**Outputs saved:**
- `results/confusion_matrix.png`
- `results/feature_importance.png`

![Evaluation Code](screenshots/step_6_6_1Evaluation_script_code.png)

![Evaluation Result](screenshots/step_6_3_evaluation_result.png)

---

### Step 6 — Feature Importance Analysis

Random Forest calculates feature importance as each feature's contribution to decision splits across all trees. The chart confirms that security behavioural indicators (failed logins, file downloads, off-hours access) matter far more than job role — a finding consistent with real-world insider threat research.

![Feature Importance Chart](screenshots/step_6_feature_importance.png)

---

### Step 7 — Streamlit Installation & Launch

Streamlit installed and dashboard launched locally. The ML model is converted into a usable product accessible via web browser.

![Streamlit Install](screenshots/step_7_8_6_pip_install_streamlit.png)

![Streamlit Launch](screenshots/step_8_7_Streamlit_app.png)

![App Running with URL](screenshots/app_8_6_result_with_url.png)

---

### Step 8 — Streamlit Dashboard (`app.py`)

A three-tab interactive web application built for non-technical security analysts.

**Tab 1 — Manual Input**
Enter individual employee behaviour data and receive an instant risk prediction:
- Access Count, Failed Login Attempts, Off-Hours Access, File Downloads
- Stress Level (slider), Job Satisfaction (slider)
- User Role and Department (dropdowns)

![Dashboard Manual Input](screenshots/step_9_9_1-website_dashboard.png)

![Manual Input Form](screenshots/9_2_manual_upload_dashboard.png)

**Tab 2 — Batch Upload**
Upload a CSV file of multiple employees:
- Download CSV template
- Upload and validate data
- Predict risk level for all rows simultaneously
- Download predictions as CSV

![Batch Upload](screenshots/9_3_upload_dashboard.png)

![Batch Upload Sample](screenshots/9_4_upload_sample_1_valid_batch.png)

![Predicted Risk Levels](screenshots/9_5_upload_risk_level.png)

**Tab 3 — Analytics**
Visualise risk distribution across the uploaded workforce:
- Bar chart: Predicted Risk Level Distribution
- Pie chart: Risk Level Breakdown
- Downloadable pie chart

![Risk Analytics](screenshots/9_6_risk_analysis_bar_graph_.png)

**App Code:**

![App Code Tab Setup](screenshots/app__py_8_1.png)

![App Code Manual Input](screenshots/app_py_8_2.png)

![App Code Analytics](screenshots/app_py_8_4.png)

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

- The dataset is synthetic and may not fully capture the complexity and unpredictability of real-world insider behaviour
- The model shows lower recall for High-risk users, which is critical in security-sensitive environments
- Feature relationships are based on a predefined risk formula, which may introduce bias and limit generalisation
- The current system does not incorporate temporal or sequential user behaviour, which is often important in detecting insider threats

---

## Future Work

- Incorporate real-world behavioural and cybersecurity datasets to improve model realism and robustness
- Apply advanced explainability techniques such as SHAP (SHapley Additive Explanations) to better interpret individual predictions
- Enhance the model with time-series analysis to capture behavioural trends over time
- Address class imbalance using techniques like SMOTE or class weighting to improve High-risk detection
- Deploy the system as a scalable web service or API for integration into real-world healthcare security systems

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
