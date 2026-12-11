from fastapi import FastAPI
from typing import List

app = FastAPI()

@app.get("/")
def get_students():
    return{
        "message": "Welcome to FastAPI",
        "students": ["Rahul","Amit","Priya"]
    }