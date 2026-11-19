
import pandas as pd
from pathlib import Path
from predict import predict_churn

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "data" / "cleaned" / "Telco-Customer-Churn-Cleaned.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "cleaned" / "Customer_Churn_Predictions.csv"

# Load cleaned customer data
df = pd.read_csv(DATA_PATH)

# Separate customer details and actual churn
X = df.drop(columns=["customerID", "Churn"])

# Generate predictions using the final ML model
predictions = predict_churn(X)

# Combine customer details and predictions
final_df = pd.DataFrame({
    "customerID": df["customerID"],
    "Actual_Churn": df["Churn"],
    "Churn_Probability": predictions["Churn_Probability"],
    "Predicted_Churn": predictions["Predicted_Churn"],
    "Risk_Category": predictions["Risk_Category"]
})

# Export results
final_df.to_csv(OUTPUT_PATH, index=False)

print("Predictions exported successfully!")
print("Total customers:", len(final_df))
print("\nPrediction distribution:")
print(final_df["Predicted_Churn"].value_counts())
print("\nRisk distribution:")
print(final_df["Risk_Category"].value_counts())
print("\nSaved at:", OUTPUT_PATH)
