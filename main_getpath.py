from fastapi import FastAPI , HTTPException
from typing import Dict

app = FastAPI()

#Sample student data
students: Dict[int, dict] = {
    1: {"id": 1, "name": "Aarav", "Branch": "Computer Science and Engineering", "year": 3},
    2: {"id": 2, "name": "Diya", "Branch": "Electronics and Communication Engineering", "year":2},
    3: {"id":3, "name": "Rohan","Branch":"Mechanical Engineering", "year": 4},
    4: {"id":4, "name": "Sneha","Branch": "Civil Engineering","year":4},
    5: {"id":4, "name": "Karan","Branch": "Artificial Intelligence and Machine Learing","year":4}}

@app.get("/students/{student_id}")
def get_student(student_id: int):
    
    #check if student exists
    if student_id in students:
        return students[student_id]
    else:
        raise HTTPException(
            status_code = 404,
            detail = f"Student with ID {student_id} not found"
        )