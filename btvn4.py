num_branches = 0
while True:
    num_branches = int(input("Nhập số lượng chi nhánh: "))
    if num_branches > 0:
        break  
    else:
        print("Số lượng chi nhánh không hợp lệ. Chương trình kết thúc.")
        break 

for branch_index in range(1, num_branches + 1):  
    print(f"Chi nhánh {branch_index}:")

    class_index = 1
    while class_index <= 2:  
        
        students_count = int(input(f"Nhập số học viên đi học của lớp {class_index}: "))

        if students_count < 0:
            print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            continue  

        if students_count == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        
        elif students_count >= 20:
            print(f"Chi nhánh {branch_index} - Lớp {class_index}: Lớp học ổn định")

        else:
            print(f"Chi nhánh {branch_index} - Lớp {class_index}: Lớp cần được nhắc nhở theo dõi")

        class_index += 1 

    # Bước 1: Dùng vòng lặp while để kiểm tra điều kiện số lượng chi nhánh kiểm tra để không nhập sô âm 
    # Bước 2: Sử dụng 2 vòng lặp for lồng nhau : vòng for đầu tiên để duyệt qua chi nhánh , vòng for thứ 2 dùng để duyệt qua từng lớp 
    # Bước 3: sử dụng if else trong các vòng để kiểm tra các điều kiện 