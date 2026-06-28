from fastapi import FastAPI

app = FastAPI()

# Danh sách sinh viên mẫu
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"}
]

# 1. Lấy danh sách sinh viên
@app.get("/students")
def get_students():
    return {
        "message": "Danh sách sinh viên",
        "data": students
    }

# 2. Xem chi tiết sinh viên
@app.get("/students/detail")
def get_student_detail():
    return {
        "message": "Thông tin chi tiết sinh viên",
        "data": students[0]
    }

# 3. Thêm sinh viên
@app.post("/students")
def create_student():
    return {
        "message": "Thêm sinh viên thành công"
    }

# 4. Cập nhật sinh viên
@app.put("/students/update")
def update_student():
    return {
        "message": "Cập nhật sinh viên thành công"
    }

# 5. Xóa sinh viên
@app.delete("/students/delete")
def delete_student():
    return {
        "message": "Xóa sinh viên thành công"
    }

# 6. Thống kê sinh viên
@app.get("/students/statistics")
def get_student_statistics():
    return {
        "message": "Thống kê sinh viên",
        "total_students": len(students),
        "active_students": sum(
            1 for student in students
            if student["status"] == "active"
        )
    }

# 7. Endpoint sáng tạo: Sinh viên đang học
@app.get("/students/active")
def get_active_students():
    active_students = [
        student for student in students
        if student["status"] == "active"
    ]

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }

# 8. Endpoint sáng tạo: Sinh viên xuất sắc
@app.get("/students/top")
def get_top_students():
    return {
        "message": "Danh sách sinh viên xuất sắc",
        "data": [
            {
                "id": 1,
                "name": "An",
                "GPA": 3.9
            },
            {
                "id": 3,
                "name": "Cuong",
                "GPA": 3.8
            }
        ]
    }