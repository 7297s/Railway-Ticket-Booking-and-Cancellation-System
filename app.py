from fastapi import FastAPI

app = FastAPI()

students = {
    1: {"name": "Rahul", "branch": "CSE"},
    2: {"name": "Aman", "branch": "ECE"},
    3: {"name": "Shiven", "branch": "AIC"}
}
@app.get("/students")
def get_students():
    
    return students


@app.get("/students/{student_id}")
def get_student(student_id: int):

    return students.get(student_id, {"error": "Student not found"})

