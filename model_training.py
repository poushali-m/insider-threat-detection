import json
import os
import sys

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split


def configure_stdout() -> None:
    """
    Enable line-buffered output where supported, improving terminal feedback in some IDEs.
    """
    # sys.stdout.reconfigure exists on text streams in modern Python, but not all environments support it.
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(line_buffering=True)
        except (ValueError, AttributeError, OSError):
            # ValueError: I/O operation on closed file
            # AttributeError: reconfigure exists but not supported by stream implementation
            # OSError: underlying stream does not support the operation
            pass


def load_dataset(csv_path: str) -> pd.DataFrame:
    """
    Load the processed dataset with explicit error handling.
    """
    if not os.path.exists(csv_path):
        print("Error: Processed dataset not found.")
        print(f"Expected path: {csv_path}")
        sys.exit(1)

    try:
        return pd.read_csv(csv_path)
    except pd.errors.EmptyDataError:
        print("Error: The processed CSV file is empty.")
        sys.exit(1)
    except pd.errors.ParserError:
        print("Error: The processed CSV file could not be parsed (invalid CSV format).")
        sys.exit(1)
    except UnicodeDecodeError:
        print("Error: Encoding issue while reading the CSV file.")
        sys.exit(1)
    except PermissionError:
        print("Error: Permission denied while trying to read the CSV file.")
        sys.exit(1)


def one_hot_encode_if_needed(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ensure role and department are available as one-hot columns.
    If raw 'Role'/'Department' columns exist, encode them.
    If not, assume one-hot columns may already exist.
    """
    roles = ["Admin", "Technician", "Doctor", "Nurse", "Clerk"]
    departments = ["ER", "ICU", "Surgery", "Administration", "Radiology"]

    if "Role" in df.columns:
        for r in roles:
            col_name = f"Role_{r}"
            if col_name not in df.columns:
                df[col_name] = (df["Role"] == r).astype(int)

    if "Department" in df.columns:
        for d in departments:
            col_name = f"Dept_{d}"
            if col_name not in df.columns:
                df[col_name] = (df["Department"] == d).astype(int)

    return df


def build_xy(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """
    Build feature matrix X and target vector y with safe column dropping.
    """
    if "Risk_Level" not in df.columns:
        print("Error: Required target column 'Risk_Level' is missing from the dataset.")
        sys.exit(1)

    y = df["Risk_Level"].map({"Low": 0, "Medium": 1, "High": 2})
    if y.isna().any():
        invalid = df.loc[y.isna(), "Risk_Level"].unique()
        print("Error: Invalid Risk_Level values detected:", list(invalid))
        print("Allowed values: Low, Medium, High")
        sys.exit(1)

    drop_cols = [c for c in ["User_ID", "Risk_Level", "Risk_Score", "Role", "Department"] if c in df.columns]
    X = df.drop(columns=drop_cols)

    if X.shape[1] == 0:
        print("Error: No feature columns available after preprocessing.")
        sys.exit(1)

    return X, y


def main() -> None:
    """

    :rtype: object
    """
    configure_stdout()

    file_path = "data/processed/processed_insider_data.csv"

    # Step 1: Load processed dataset
    data = load_dataset(file_path)
    print("Data loaded successfully for model training.")
    print(f"Rows: {len(data)} | Columns: {len(data.columns)}")

    # Step 2: Ensure one-hot columns exist (if raw columns present)
    data = one_hot_encode_if_needed(data)

    # Step 3: Prepare X and y
    X, y = build_xy(data)

    # Step 4: Train/test split (stratified to preserve class distribution)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Step 5: Train model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
    )
    model.fit(X_train, y_train)
    print("Model training completed successfully.")

    # Step 6: Evaluate model
    y_pred = model.predict(X_test)

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["Low", "Medium", "High"]))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    recall = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)

    print("\nEvaluation Metrics (weighted):")
    print(f"Accuracy  : {accuracy:.4f}")
    print(f"Precision : {precision:.4f}")
    print(f"Recall    : {recall:.4f}")
    print(f"F1-score  : {f1:.4f}")

    # Step 7: Save model
    os.makedirs("results", exist_ok=True)
    model_path = "results/random_forest_model.joblib"
    joblib.dump(model, model_path)
    print(f"\nTrained model saved successfully to: {model_path}")

    # Step 8: Save feature names (exact order expected by the Streamlit app)
    feature_names = list(X.columns)
    feature_path = "results/feature_names.json"
    with open(feature_path, "w", encoding="utf-8") as f:
        json.dump(feature_names, f)
    print(f"Feature metadata saved successfully to: {feature_path}")


if __name__ == "__main__":
    main()
