import pandas as pd
import numpy as np
import os

# Ensure data/raw directory exists
os.makedirs('data/raw', exist_ok=True)

# Set random seed for reproducibility
np.random.seed(42)

# Generate synthetic user data
num_users = 300
data = pd.DataFrame({
    'User_ID': [f'U{i:03}' for i in range(1, num_users + 1)],
    'Job_Role': np.random.choice(['Doctor', 'Nurse', 'Admin', 'Technician'], num_users),
    'Access_Count': np.random.randint(20, 200, num_users),
    'Off_Hours_Access': np.random.randint(0, 15, num_users),
    'Failed_Logins': np.random.randint(0, 10, num_users),
    'File_Downloads': np.random.randint(10, 300, num_users),
    'Stress_Level': np.random.uniform(0, 1, num_users)
})

# Simple risk scoring logic
data['Risk_Score'] = (
        0.4 * (data['Failed_Logins'] / 10) +
        0.3 * (data['Off_Hours_Access'] / 15) +
        0.2 * (data['File_Downloads'] / 300) +
        0.1 * data['Stress_Level']
)

# Categorize risk levels
data['Risk_Level'] = pd.cut(
    data['Risk_Score'], bins=[-0.01, 0.33, 0.66, 1.0],
    labels=['Low', 'Medium', 'High']
)

# Save CSV
data.to_csv('data/raw/synthetic_insider_data.csv', index=False)
print("✅ Synthetic data generated and saved to data/raw/synthetic_insider_data.csv")
