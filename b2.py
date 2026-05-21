# Vị trí đặt biến total_students
# - lỗi: Đặt ngoài vòng lặp 'for branch' làm dữ liệu bị cộng dồn
#   giữa các chi nhánh.
# - sửa: Đặt trong vòng lặp 'for branch' để hệ thống tự động reset tổng 
#   về 0 mỗi khi chuyển tính toán chi nhánh mới.

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    total_students = 0
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count   
    print(f"Chi nhánh {branch}: {total_students} học viên")