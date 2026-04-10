from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

import cloudpickle

with open("/Users/hawraanasser/Desktop/AIE Assignment 1/models/salary_pipeline-2.pkl", "rb") as f:
    model = cloudpickle.load(f)
# Create app
app = FastAPI()

# Define input schema
class JobInput(BaseModel):
    work_year: int
    experience_level: str
    employment_type: str
    job_title: str
    employee_residence: str
    remote_ratio: int
    company_location: str
    company_size: str
    
# Test route
@app.get("/")
def home():
    return {"message": "API is working"}

# Prediction route
@app.post("/predict")
def predict(input_data: JobInput):
    # Convert input to DataFrame
    df = pd.DataFrame([input_data.dict()])
    
    # Predict
    prediction = model.predict(df)[0]
    
    return {"predicted_salary": prediction}

