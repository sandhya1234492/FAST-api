from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
import joblib

app = FastAPI(title="Student Placement Prediction API")

model = joblib.load("student_placement_model.pkl")


class Student(BaseModel):
    cgpa: float = Field(ge=0, le=10)
    tenth_percentage: float = Field(ge=0, le=100)
    twelfth_percentage: float = Field(ge=0, le=100)
    aptitude_score: float = Field(ge=0, le=100)
    communication_score: float = Field(ge=0, le=100)
    coding_score: float = Field(ge=0, le=100)
    internship: str
    projects_completed: int = Field(ge=0)
    certifications: int = Field(ge=0)
    branch: str


@app.get("/")
def home():
    return {"message": "Student Placement Prediction API is running"}


@app.post("/predict")
def predict(student: Student):

    student_data = pd.DataFrame([student.model_dump()])

    prediction = model.predict(student_data)[0]

    probabilities = model.predict_proba(student_data)[0]

    classes = model.named_steps["classifier"].classes_

    probability = float(
        probabilities[list(classes).index(prediction)]
    )

    return {
        "prediction": prediction,
        "model_probability": round(probability * 100, 2)
    }