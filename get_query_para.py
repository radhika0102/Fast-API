from fastapi import FastAPI

app = FastAPI()

# Sample student data
students = [
    {"id": 1, "name": "Aarav", "Branch": "Computer Science and Engineering", "year": 3},
    {"id": 2, "name": "Diya", "Branch": "Electronics and Communication Engineering", "year": 2},
    {"id": 3, "name": "Rohan", "Branch": "Mech", "year": 4},
    {"id": 4, "name": "Sneha", "Branch": "Civil Engineering", "year": 4},
    {"id": 5, "name": "Karan", "Branch": "Artificial Intelligence and Machine Learning", "year": 4}
]

@app.get("/students")
def get_students(Branch: str):

    # Empty list for filtered students
    result = []

    # Loop through all students
    for student in students:

        # Match the branch
        if student["Branch"] == Branch:
            result.append(student)

    return result