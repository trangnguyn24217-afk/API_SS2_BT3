from fastapi import FastAPI
from typing import List, Dict, Any

app = FastAPI(
    title="Student Management API",
    description="API quản lý sinh viên"
)

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students() -> Dict[str, Any]:
    active_students = [
        student for student in students 
        if student["status"] == "active"
    ]
    
    if active_students:
        response = {
            "message": "Danh sách sinh viên đang học",
            "data": active_students
        }
    else:
        response = {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    
    return response
