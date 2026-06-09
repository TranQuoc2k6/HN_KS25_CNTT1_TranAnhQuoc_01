employees = [
    {
        "id": "NV001",
        "name": "Nguyen Van A",
        "salary": 400000,
        "work_number": 25,
        "extra_money": 1500000,
        "total_salary": 11500000,
        "rank_salary": "Khá"  
    }
]

def show_employees(employees_list):
    print("--- THÔNG TIN NHÂN VIÊN ---")
    print(f"{'ID':<10}| {'Họ và tên':<20}| {'Lương cơ bản':<15}| {'Ngày làm việc':<15}| {'Tiền trợ cấp':<15}| {'Tổng lương':<15}| {'Phân loại thu nhập':<15}")
    print("-" * 120)
    for elm in employees_list:
        print(f"{elm["id"]:<10}| {elm["name"]:<20}| {elm["salary"]:<15}| {elm["work_number"]:<15}| {elm["extra_money"]:<15}| {elm["total_salary"]:<15}| {elm["rank_salary"]:<15}")
    print("-" * 120)

def check_salary(sum_salary):
    if sum_salary >= 30000000:
        return "Cao"
    elif sum_salary >= 15000000:
        return "Khá"
    elif sum_salary >= 9000000:
        return "Trung bình"
    else: 
        return "Thấp"

def add_employee(employees_list):
    flag = 0
    print("--- THÊM NHÂN VIÊN ---")
    id_input = input("Nhập id nhân viên mới: ").strip().upper()
    while id_input == "":
        print("Mã nhân viên không được để trống!")
        id_input = input("Nhập id nhân viên mới: ").strip().upper()
    for elm in employees_list:
        if id_input == elm["id"]:
            flag = 1
            print("Mã nhân viên đã tồn tại! Không thể thêm nhân viên.")
    if flag == 0:
        name_input = input("Nhập họ và tên nhân viên: ").strip().title()
        while name_input == "":
            print("Tên nhân viên không được để trống!")
            name_input = input("Nhập họ và tên nhân viên: ").strip().title()
        
        try:
            salary_input = float(input("Nhập lương cơ bản: "))
            while salary_input < 0:
                print("Lương cơ bản phải lớn hơn hoặc bằng 0")
                salary_input = float(input("Nhập lương cơ bản: "))

            work_number_input = int(input("Nhập số ngày công làm việc: "))
            while work_number_input < 0 or work_number_input > 31: 
                print("Số ngày công phải nằm trong khoảng hợp lệ từ 0 đến 31 ngày")
                work_number_input = int(input("Nhập số ngày công làm việc: "))

            extra_money_input = float(input("Nhập số tiền phụ cấp cơ bản: "))
            while extra_money_input < 0:
                print("Tiền phụ cấp phải lớn hơn hoặc bằng 0")
                extra_money_input = float(input("Nhập số tiền phụ cấp cơ bản: "))

            total_salary = (salary_input * work_number_input) + extra_money_input

            rank = check_salary(total_salary)
            
            child_dic = {
                "id": id_input,
                "name": name_input,
                "salary": salary_input,
                "work_number": work_number_input,
                "extra_money": extra_money_input,
                "total_salary": total_salary,
                "rank_salary": rank 
            }

            employees_list.append(child_dic)

            print("Thêm nhân viên thành công!")
            
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập số.")

def update_employee(employess_list):
    flag = 0
    print("--- CẬP NHẬT THÔNG TIN NHÂN VIÊN ---")
    id_input_update = input("Nhập mã nhân viên cần cập nhật: ").strip().upper()
    while id_input_update == "":
        print("Mã nhân viên không được để trống!")
        id_input_update = input("Nhập mã nhân viên cần cập nhật: ").strip().upper()

    for elm in employess_list:
        if id_input_update == elm["id"]:
            flag = 1

            try:
                salary_input_update = float(input("Nhập lương cơ bản: "))
                while salary_input_update < 0:
                    print("Lương cơ bản phải lớn hơn hoặc bằng 0")
                    salary_input_update = float(input("Nhập lương cơ bản: "))

                work_number_input_update = int(input("Nhập số ngày công làm việc: "))
                while work_number_input_update < 0 or work_number_input_update > 31: 
                    print("Số ngày công phải nằm trong khoảng hợp lệ từ 0 đến 31 ngày")
                    work_number_input_update = int(input("Nhập số ngày công làm việc: "))

                extra_money_input_update = float(input("Nhập số tiền phụ cấp cơ bản: "))
                while extra_money_input_update < 0:
                    print("Tiền phụ cấp phải lớn hơn hoặc bằng 0")
                    extra_money_input_update = float(input("Nhập số tiền phụ cấp cơ bản: "))

            except ValueError:
                print("Dữ liệu không hợp lệ! Vui lòng nhập số.")

            elm["salary"] = salary_input_update
            elm["work_number"] = work_number_input_update
            elm["extra_money"] = extra_money_input_update

            print("Sửa thông tin nhân viên thành công!")

    
    if flag == 0:
        print("Mã nhân viên không tồn tại!")

def delete_employee(employees_list):
    print("--- XÓA NHÂN VIÊN ---")
    flag = 0
    id_input_delete = input("Nhập mã nhân viên muốn xóa: ").strip().upper()
    while id_input_delete == "":
        print("Mã nhân viên không được để trống!")
        id_input_delete = input("Nhập mã nhân viên muốn xóa: ").strip().upper()

    for i, elm in enumerate(employees_list):
        if id_input_delete == elm["id"]:
            flag = 1
            employees_list.pop(i)
            print("Đã xóa thành công!")
    
    if flag == 0:
        print("Mã nhân viên không tồn tại!")

def search_employee(employees_list):
    print("--- TÌM NHÂN VIÊN ---")
    flag = 0
    id_input_search = input("Nhập mã nhân viên: ").strip().upper()
    while id_input_search == "":
        print("Mã nhân viên không được để trống!")
        id_input_search = input("Nhập mã nhân viên: ").strip().upper()

    for elm in employees_list:
        if id_input_search == elm["id"]:
            flag = 1
            print(elm)

    if flag == 0:
        print("Mã nhân viên không tồn tại!")

def main():
    while True:
        print("""
======================================
            MENU LỰA CHỌN   
======================================
1. Hiển thị danh sách nhân viên
2. Tiếp nhận nhân viên mới
3. Cập nhật thông tin và ngày công
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thống kê quỹ lương và nhân sự
7. Thoát chương trình
""")
        choice = input("Nhập lựa chọn của bạn: ")
        print()
        match choice: 
            case "1":
                show_employees(employees)
            case "2":
                add_employee(employees)
            case "3":
                update_employee(employees)
            case "4":
                delete_employee(employees)
            case "5":
                search_employee(employees)
            case "6":
                print()
            case "7":
                print("Đã thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại")


main()