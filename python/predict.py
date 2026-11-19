# Create a reusable Python prediction script, create a standalone Python script.


import joblib
import pandas as pd
import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "final_churn_model.pkl"

model_artifact = joblib.load(MODEL_PATH)

model = model_artifact["model"]
threshold = model_artifact["threshold"]

def predict_churn(customer_data):

    probability = model.predict_proba(customer_data)[:, 1]
    prediction = (probability >= threshold).astype(int)

    risk = np.select(
        [probability >= 0.70, probability >= 0.40],
        ["High Risk", "Medium Risk"],
        default="Low Risk"
    )

    return pd.DataFrame({
        "Churn_Probability": probability,
        "Predicted_Churn": np.where(prediction == 1, "Yes", "No"),
        "Risk_Category": risk
    })
