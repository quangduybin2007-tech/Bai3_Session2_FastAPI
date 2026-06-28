from fastapi import FastAPI

app = FastAPI()

# 1. Khai báo danh sách sinh viên ban đầu theo yêu cầu nghiệp vụ
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# 2. Định nghĩa API endpoint GET /students/active
@app.get("/students/active", tags=["Students"])
def get_active_students():
    """
    API lấy danh sách toàn bộ các sinh viên có trạng thái đang học (status == 'active').
    """
    # Sử dụng List Comprehension để lọc sinh viên có status là 'active'
    active_students = [student for student in students if student["status"] == "active"]
    
    # Xử lý bẫy dữ liệu: Trường hợp không có sinh viên nào đang học
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    # Trường hợp có sinh viên đang học
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }