raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    choice = int(input("""
    ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa Họ tên và tính Tuổi
    3. Tạo Mã ID và Email tự động
    4. Thoát chương trình
    =====================================
    Nhập lựa chọn của bạn (1-4):
"""))
    if choice < 1 or choice > 4:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại! và hiển thị lại menu.")
        continue
    match choice:
        case 1:
            print(f"Chuỗi dữ liệu hiện tại: \n{raw_input}")
        case 2:
            user_name = raw_input.strip().split(";")[0].strip().title()
            print(f"Họ và tên: {user_name}")
            user_age = 2026 - int(raw_input.strip().split(";")[1].strip())
            print(f"Tuổi hiện tại: {user_age} tuổi")
        case 3:
            name = user_name.split()
            birth_year = raw_input.split(";")[1].strip()
            emai = (name[0] + name[1] + name[2]).lower() + "@company.com"
            user_id = name[2].upper() + birth_year[-2:]
            
            print("=====================================")
            print("         THẺ THÀNH VIÊN MỚI          ")
            print("=====================================")
            print(f"Họ và tên: {user_name}")
            print(f"Mã ID    : {user_id}")
            print(f"Email    : {emai}")
            print("=====================================")
        case 4: 
            print("Chương trình đã dừng !")
            break
            