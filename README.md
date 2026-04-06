# Behavioural Risk Scoring Model for Insider Threats

A machine learning-based system for detecting insider threats in private healthcare, built using Python, scikit-learn, and Streamlit.

## Overview

This project builds a behavioural risk scoring model that predicts whether a healthcare employee poses a Low, Medium, or High insider threat risk based on their behavioural and cybersecurity indicators.

## Features

- Random Forest classifier trained on synthetic healthcare employee data
- Behavioural features including failed logins, off-hours access, file downloads, and stress levels
- Interactive Streamlit dashboard for real-time single-user risk prediction
- Batch CSV upload with input validation and bulk predictions
- Visual analytics including bar charts and pie charts of risk distributions
- Model achieves strong performance — 54/60 correct classifications on test set

## Project Structure

- data_generation.py — generates synthetic insider threat dataset
- preprocessing.py — cleans and normalises data, one-hot encodes roles
- model_training.py — trains Random Forest classifier, saves model and feature names
- evaluation.py — produces confusion matrix and feature importance charts
- app.py — Streamlit dashboard for real-time prediction and analytics

## Key Findings

- Failed Logins is the strongest predictor of insider threat risk (38% feature importance)
- Off-Hours Access is the second most significant indicator (23%)
- File Downloads and Stress Level also contribute meaningfully
- Model correctly identified 37 out of 38 Medium risk cases

## Tech Stack

- Python, scikit-learn, pandas, NumPy
- Streamlit, Plotly, Matplotlib
- Random Forest Classifier
- joblib for model serialisation

## How to Run

1. Install dependencies: pip install -r requirements.txt
2. Run the full pipeline: python run_project.py
3. Launch the dashboard: streamlit run app.py
