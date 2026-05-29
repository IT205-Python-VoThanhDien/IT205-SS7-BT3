raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

def get_standardized_data(data_string):
    employees = []

    emp_list = data_string.split('|')

    for emp_str in emp_list:
        fields = emp_str.split(';')

        if len(fields) == 4:
            emp_id = fields[0].strip().upper()
            emp_name = fields[1].strip().title()
            emp_dept = fields[3].strip().upper()

            raw_phone = fields[2].strip().replace('-', '')
            if raw_phone.isdigit():

                phone_formatted = f"******{raw_phone[6:]}"
            else:
                phone_formatted = "Invalid Format"
            employees.append({
                "ID": emp_id,
                "Name": emp_name,
                "Phone": phone_formatted,
                "Department": emp_dept
            })

    return employees



standardized_data = get_standardized_data(raw_data)


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Vui lòng chọn chức năng (1-4): ").strip()

    if choice == '1':
        print("\n--- DỮ LIỆU GỐC ---")
        print(raw_data)

    elif choice == '2':
        print("\n--- BÁO CÁO NHÂN SỰ ---")

        print(f"{'ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10}")
        print("-" * 65)
        for emp in standardized_data:
            print(f"{emp['ID']:<10} | {emp['Name']:<20} | {emp['Phone']:<15} | {emp['Department']:<10}")

    elif choice == '3':
        search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        found = False

        for emp in standardized_data:
            if emp['ID'] == search_id:
                print("\n--- THÔNG TIN NHÂN VIÊN ---")
                print(f"ID: {emp['ID']}")
                print(f"Họ tên: {emp['Name']}")
                print(f"Số điện thoại: {emp['Phone']}")
                print(f"Phòng ban: {emp['Department']}")
                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên.")

    elif choice == '4':
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")