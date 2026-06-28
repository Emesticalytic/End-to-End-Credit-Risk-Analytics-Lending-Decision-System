import joblib
import pandas as pd

from utils import (
    assign_risk_band,
    assign_lending_decision,
    assign_interest_rate
)


MODEL_PATH = "../models/final_credit_risk_model.pkl"
PREPROCESSOR_PATH = "../models/preprocessor.pkl"

model = joblib.load(MODEL_PATH)
preprocessor = joblib.load(PREPROCESSOR_PATH)


def make_prediction(input_data: dict) -> dict:
    df = pd.DataFrame([input_data])

    processed_data = preprocessor.transform(df)

    probability_of_default = model.predict_proba(processed_data)[:, 1][0]

    return {
        "probability_of_default": round(float(probability_of_default), 4),
        "pd_percentage": round(float(probability_of_default) * 100, 2),
        "risk_band": assign_risk_band(probability_of_default),
        "lending_decision": assign_lending_decision(probability_of_default),
        "recommended_interest_rate": assign_interest_rate(probability_of_default)
    }