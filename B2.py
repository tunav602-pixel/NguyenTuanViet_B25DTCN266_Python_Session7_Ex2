# 1. Thêm gán biến để lưu chuỗi đã xóa khoảng trắng thừa ở 2 đầu
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  ".strip()

# 2. Đổi dấu "-" thành "|" để cắt đúng các trường thông tin
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = parts[2].strip()
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)