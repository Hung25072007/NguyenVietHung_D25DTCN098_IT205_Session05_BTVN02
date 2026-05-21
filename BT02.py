""" 
    Code hiện tại được khai báo bên ngoài vòng lặp chi nhánh. 
    Khi sang chi nhánh mới: 
        + tổng cũ KHÔNG bị reset
        + hệ thống cộng dồn tiếp

    Biến tổng phải thuộc từng chi nhánh riêng.
    Nhưng hiện tại biến tổng đang dùng chung cho toàn bộ hệ thống.
 """

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch}")

    total_students = 0

    for classroom in range(1, class_count + 1):

        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: ")
        )

        total_students += student_count

    print(f"Chi nhánh {branch}: "
          f"{total_students} học viên")