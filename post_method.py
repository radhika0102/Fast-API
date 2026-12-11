from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Data validation model

class Student(BaseModel):
    name : str
    age : int
    course : str
    
#POST method
@app.post("/students")
def create_student(student: Student):
    return{
        "message" : "Student created successfully",
        "student": student
    }