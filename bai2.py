from fastapi import FastAPI

app = FastAPI()

# Giả lập dữ liệu danh sách sinh viên trong hệ thống
students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

# 1. Đổi endpoint sang /students (danh từ số nhiều)
@app.get("/students")
def get_all_students(): # 2. Tên hàm rõ nghĩa, thể hiện hành động lấy tất cả
    # 3. Trả về toàn bộ biến students thay vì students[0]
    return students