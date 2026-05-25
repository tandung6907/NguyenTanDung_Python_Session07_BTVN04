# Phân tích:
# Định dạng đầu vào mỗi phiếu: Họ tên | Tên khóa học | Mã học viên | Email
# Mã xác nhận được tạo tự động: MÃ_HV_KHÓAHỌC (viết hoa, thay khoảng trắng bằng _)


def normalize_registration(raw):
    """
    Nhận chuỗi đăng ký chuẩn hóa và trả về dict kết quả.
    Trả về None nếu dữ liệu không hợp lệ kèm thông báo lỗi.
    """
    parts = raw.strip().split("|")

    # Bẫy 2: chuỗi không đủ 4 phần sau khi tách
    if len(parts) != 4:
        return None, "Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này"

    student_name = parts[0].strip().title()    # Họ tên: viết hoa đầu mỗi từ
    course_name  = parts[1].strip().title()    # Tên khóa học: viết hoa đầu mỗi từ
    student_code = parts[2].strip().upper()    # Mã học viên: viết hoa toàn bộ
    email        = parts[3].strip().lower()    # Email: viết thường toàn bộ

    # Bẫy 3: email không chứa ký tự "@"
    if "@" not in email:
        return None, "Email không hợp lệ. Bỏ qua phiếu này"

    # Bẫy 4: mã học viên quá ngắn (ít hơn 5 ký tự)
    if len(student_code) < 5:
        return None, "Mã học viên không hợp lệ. Bỏ qua phiếu này"

    # Tạo mã xác nhận: MÃ_HV + _ + TÊN KHÓA HỌC (thay khoảng trắng bằng _)
    confirm_code = student_code + "_" + course_name.replace(" ", "_").upper()

    result = {
        "student_name"  : student_name,
        "course_name"   : course_name,
        "student_code"  : student_code,
        "email"         : email,
        "confirm_code"  : confirm_code
    }
    return result, None


def print_registration(reg):
    """In phiếu đăng ký đã chuẩn hóa ra màn hình."""
    print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f"Học viên: {reg['student_name']}")
    print(f"Khóa học: {reg['course_name']}")
    print(f"Mã học viên: {reg['student_code']}")
    print(f"Email: {reg['email']}")
    print(f"Mã xác nhận: {reg['confirm_code']}")


# Nhập số lượng phiếu đăng ký cần xử lý
try:
    total = int(input("Nhập số lượng phiếu đăng ký cần xử lý: "))
except ValueError:
    total = 0

# Bẫy 1: số lượng phiếu không hợp lệ (nhỏ hơn hoặc bằng 0)
if total <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(1, total + 1):
        print(f"\n--- Nhập phiếu đăng ký số {i} ---")
        raw_input = input("Nhập chuỗi đăng ký (Họ tên | Khóa học | Mã HV | Email): ")

        registration, error = normalize_registration(raw_input)

        if error:
            # Có lỗi: in thông báo và bỏ qua phiếu này, tiếp tục phiếu tiếp theo
            print(error)
        else:
            print_registration(registration)