from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class Student(BaseModel):
    code: str
    name: str
    email: str
    age: int

@app.post("/students", status_code=201)
def create_student(student: Student):
    if not student.name or not student.email or student.age <= 0:
        raise HTTPException(status_code=400, detail="Invalid data")

    for s in students:
        if s["code"] == student.code:
            raise HTTPException(status_code=400, detail="Code already exists")
    
    new_student = student.dict()
    new_student["id"] = len(students) + 1
    students.append(new_student)
    return new_student

@app.get("/students")
def get_students(keyword: Optional[str] = None, min_age: Optional[int] = None, max_age: Optional[int] = None):
    result = students
    
    if keyword:
        temp = []
        for s in result:
            if keyword.lower() in s["name"].lower() or keyword.lower() in s["code"].lower() or keyword.lower() in s["email"].lower():
                temp.append(s)
        result = temp
        
    if min_age is not None:
        temp = []
        for s in result:
            if s["age"] >= min_age:
                temp.append(s)
        result = temp
    
    if max_age is not None:
        temp = []
        for s in result:
            if s["age"] <= max_age:
                temp.append(s)
        result = temp
            
    return result

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if not student.name or not student.email or student.age <= 0:
        raise HTTPException(status_code=400, detail="Invalid data")

    for s in students:
        if s["id"] == student_id:
            s.update(student.dict())
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for i in range(len(students)):
        if students[i]["id"] == student_id:
            return students.pop(i)
    raise HTTPException(status_code=404, detail="Student not found")