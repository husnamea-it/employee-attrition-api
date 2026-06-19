from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from joblib import load

app = FastAPI()

model = load("attrition_model1.joblib")

class EmployeeInput(BaseModel):
    id: int
    Age: int
    BusinessTravel: str
    DailyRate: int
    Department: str
    DistanceFromHome: int
    Education: int
    EducationField: str
    EmployeeCount: int
    EnvironmentSatisfaction: int
    Gender: str
    HourlyRate: int
    JobInvolvement: int
    JobLevel: int
    JobRole: str
    JobSatisfaction: int
    MaritalStatus: str
    MonthlyIncome: int
    MonthlyRate: int
    NumCompaniesWorked: int
    Over18: str
    OverTime: str
    PercentSalaryHike: int
    PerformanceRating: int
    RelationshipSatisfaction: int
    StandardHours: int
    StockOptionLevel: int
    TotalWorkingYears: int
    TrainingTimesLastYear: int
    WorkLifeBalance: int
    YearsAtCompany: int
    YearsInCurrentRole: int
    YearsSinceLastPromotion: int
    YearsWithCurrManager: int

@app.get("/")
def home():
    return {"message": "Employee Attrition Predictor API Running"}

@app.post("/predict")
def predict(data: EmployeeInput):

    df = pd.DataFrame([data.model_dump()])

    prediction = model.predict(df)[0]

    return {
        "prediction": int(prediction),
        "attrition": "Yes" if prediction == 1 else "No"
    }