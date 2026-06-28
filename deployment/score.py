
import json
import joblib
import numpy as np
import pandas as pd
import os


def init():
    global model

    model_path = os.path.join(
        os.getenv("AZUREML_MODEL_DIR"),
        "final_credit_risk_model.pkl"
    )

    model = joblib.load(model_path)


def run(raw_data):
    try:
        data = json.loads(raw_data)

        input_data = pd.DataFrame(data["data"])

        probabilities = model.predict_proba(input_data)[:, 1]

        results = []

        for pd_score in probabilities:
            if pd_score < 0.10:
                risk_band = "Low Risk"
                decision = "Approve"
                interest_rate = 5.50
            elif pd_score < 0.30:
                risk_band = "Medium Risk"
                decision = "Standard Review"
                interest_rate = 7.50
            elif pd_score < 0.60:
                risk_band = "High Risk"
                decision = "Manual Underwriting"
                interest_rate = 10.50
            else:
                risk_band = "Very High Risk"
                decision = "Reject"
                interest_rate = 14.50

            results.append({
                "probability_of_default": round(float(pd_score), 4),
                "risk_band": risk_band,
                "lending_decision": decision,
                "recommended_interest_rate": interest_rate
            })

        return results

    except Exception as e:
        return {"error": str(e)}
