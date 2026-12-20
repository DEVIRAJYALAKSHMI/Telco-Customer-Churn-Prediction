

from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
MODEL_PATH = BASE_DIR / "models" / "churn_prediction_model.pkl"

# Check required files
if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not FRONTEND_DIR.exists():
    raise FileNotFoundError(f"Frontend folder not found: {FRONTEND_DIR}")

# Load ML model
model = joblib.load(MODEL_PATH)

# Initialize FastAPI
app = FastAPI(
    title="Telco Customer Churn Prediction API",
    description="Machine Learning based customer churn prediction",
    version="1.0"
)

# Serve CSS and JavaScript
app.mount(
    "/css",
    StaticFiles(directory=FRONTEND_DIR / "css"),
    name="css"
)

app.mount(
    "/js",
    StaticFiles(directory=FRONTEND_DIR / "js"),
    name="js"
)

# Home page
@app.get("/", include_in_schema=False)
def serve_homepage():
    return FileResponse(FRONTEND_DIR / "index.html")


# Other frontend pages
@app.get("/{page}.html", include_in_schema=False)
def serve_pages(page: str):
    allowed_pages = ["dashboard", "prediction", "about"]

    if page not in allowed_pages:
        raise HTTPException(status_code=404, detail="Page not found")

    return FileResponse(FRONTEND_DIR / f"{page}.html")


# Input structure
class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: str
    Partner: str
    Dependents: str
    tenure: int = Field(ge=0)
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float = Field(ge=0)
    TotalCharges: float = Field(ge=0)


# Prediction API
@app.post("/predict")
def predict_churn(customer: CustomerData):
    try:
        customer_data = pd.DataFrame([customer.model_dump()])

        prediction = model.predict(customer_data)
        probability = model.predict_proba(customer_data)

        churn_probability = float(probability[0][1] * 100)
        result = "Churn" if int(prediction[0]) == 1 else "Stay"

        return {
            "prediction": result,
            "churn_probability": round(churn_probability, 2),
            "message": (
                "Customer is likely to leave."
                if result == "Churn"
                else "Customer is likely to stay."
            )
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
