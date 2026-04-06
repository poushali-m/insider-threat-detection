import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import os

# Define file paths
input_path = 'data/raw/synthetic_insider_data.csv'
output_dir = 'data/processed'
output_path = os.path.join(output_dir, 'processed_insider_data.csv')

# Check input file
if not os.path.exists(input_path):
    raise FileNotFoundError(f"Input file not found at {input_path}")

# Load data
data = pd.read_csv(input_path)
print("✅ Raw data loaded successfully!")

# One-hot encode job roles
data = pd.get_dummies(data, columns=['Job_Role'], prefix='Role')

# Normalise numeric columns
scaler = MinMaxScaler()
numeric_cols = ['Access_Count', 'Off_Hours_Access', 'Failed_Logins', 'File_Downloads', 'Stress_Level']
data[numeric_cols] = scaler.fit_transform(data[numeric_cols])

# Save processed data
os.makedirs(output_dir, exist_ok=True)
data.to_csv(output_path, index=False)
print(f"✅ Preprocessing complete! File saved to {output_path}")
