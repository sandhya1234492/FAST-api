from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class Student(BaseModel):
    id: int
    name: str

@app.get("/")
def home():
    return {"message": "This is home page"}

@app.get("/about")
def about():
    return {"message": "This is about page"}

@app.post("/students")
def create_student(student: Student):
    return{
        "message" : "Student created",
        "name" : "student.name",
        "age": "student.age"
    }