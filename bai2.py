# Phần 1: Phân tích lỗi
# Endpoint hiện tại trong source code là gì?
# Endpoint hiện tại là /student.
# Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
# Trong source code chỉ khai báo route @app.get("/student"), không có route /students. Vì vậy khi frontend hoặc tester gọi GET /students, FastAPI không tìm thấy endpoint tương ứng nên trả về lỗi 404 Not Found.
# Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
# Endpoint /student là danh từ số ít, thường dùng để biểu diễn một sinh viên. Trong khi yêu cầu nghiệp vụ là lấy toàn bộ danh sách sinh viên nên endpoint nên dùng danh từ số nhiều là /students để đúng chuẩn RESTful và phản ánh đúng tài nguyên cần truy cập.
# Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
# Dòng return students[0] chỉ trả về phần tử đầu tiên trong danh sách, tức chỉ có một sinh viên. Trong khi yêu cầu của khách hàng là API phải trả về toàn bộ danh sách sinh viên để frontend hiển thị đầy đủ dữ liệu.
# API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
# API đúng là:
# GET /students

# Sửa lỗi


from fastapi import FastAPI
app = FastAPI()

students = [
{"id": 1, "name": "An"},
{"id": 2, "name": "Binh"},
{"id": 3, "name": "Cuong"}
]

@app.get("/students")
def get_students():
    return students