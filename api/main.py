from fastapi import FastAPI

from schemas import LoanApplication
from predict import make_prediction


app = FastAPI(
    title="Credit Risk Prediction API",
    description="API for predicting Probability of Default, Risk Band, Lending Decision and Recommended Interest Rate.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Credit Risk Prediction API is running."
    }


@app.post("/predict")
def predict(application: LoanApplication):
    input_data = application.model_dump()
    prediction = make_prediction(input_data)
    return prediction