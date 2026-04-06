import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
import numpy as np

# Step 1: Load the saved model
model = joblib.load('results/random_forest_model.joblib')
print("✅ Model loaded successfully!")

# Step 2: Load the test dataset again (same one used for model testing)
# We'll split the data again the same way as before to reproduce evaluation
data = pd.read_csv('data/processed/processed_insider_data.csv')

# Prepare features and labels
X = data.drop(columns=['User_ID', 'Risk_Level', 'Risk_Score'])
y = data['Risk_Level'].map({'Low': 0, 'Medium': 1, 'High': 2})

# Split the same way (same random_state ensures same split)
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 3: Make predictions
y_pred = model.predict(X_test)

# Step 4: Plot the confusion matrix
cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['Low', 'Medium', 'High'])
disp.plot(cmap='Blues')
plt.title('Confusion Matrix - Random Forest Model')
plt.savefig('results/confusion_matrix.png')
plt.show()
print("✅ Confusion matrix saved to 'results/confusion_matrix.png'")

# Step 5: Show feature importance
importances = model.feature_importances_
features = X.columns
indices = np.argsort(importances)[::-1]

plt.figure(figsize=(10, 6))
plt.title('Feature Importance')
plt.bar(range(len(importances)), importances[indices], align='center')
plt.xticks(range(len(importances)), features[indices], rotation=90)
plt.tight_layout()
plt.savefig('results/feature_importance.png')
plt.show()
print("✅ Feature importance chart saved to 'results/feature_importance.png'")

