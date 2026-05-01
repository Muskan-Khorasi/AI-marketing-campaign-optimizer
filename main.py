from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

model = joblib.load('campaign_model.joblib')
scaler = joblib.load('scaler.joblib')

class CustomerData(BaseModel):
    Age: int
    Income: float
    TotalSpend: float
    TotalPurchases: int
    Recency: int
    NumWebVisitsMonth: int
    TotalCampaignsAccepted: int
    Kidhome: int
    Teenhome: int
    Education: int
    Marital_Status: int
    CustomerTenureDays: int

@app.get("/")
def home():
    return {"message": "Campaign Optimizer API is running"}

@app.post("/predict")
def predict(data: CustomerData):
    features = np.array([[
        data.Age, data.Income, data.TotalSpend,
        data.TotalPurchases, data.Recency,
        data.NumWebVisitsMonth, data.TotalCampaignsAccepted,
        data.Kidhome, data.Teenhome, data.Education,
        data.Marital_Status, data.CustomerTenureDays
    ]])

    features_scaled = scaler.transform(features)
    prediction = model.predict(features_scaled)[0]
    probability = model.predict_proba(features_scaled)[0][1]

    return {
        "will_respond": bool(prediction),
        "probability": round(float(probability), 4),
        "audience_score": round(float(probability) * 100, 1)
    }