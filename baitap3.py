# Danh sách học viên ban đầu
students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

# ==============================================================================
# HÀM PHỤ TRỢ (HELPER FUNCTIONS)
# ==============================================================================

def find_student_by_id(student_list, student_id):
    """Tìm học viên theo ID. Trả về vị trí (index) nếu tìm thấy, ngược lại trả về -1."""
    for index in range(len(student_list)):
        if student_list[index]["student_id"] == student_id:
            return index
    return -1


def validate_score(score_input):
    """
    Kiểm tra điểm số hợp lệ (Bẫy 2).
    Trả về giá trị float nếu hợp lệ, trả về None nếu không hợp lệ.
    """
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return score
        else:
            return None
    except ValueError:
        return None


def get_rank(average_score):
    """Nhận vào điểm trung bình và trả về chuỗi xếp loại học lực."""
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


# ==============================================================================
# HÀM CHỨC NĂNG CHÍNH (MAIN FUNCTIONS)
# ==============================================================================

def display_students(student_list):
    """Chức năng 1: Hiển thị danh sách học viên."""
    if len(student_list) == 0:
        print('Danh sách học viên hiện đang trống.')
        return
    
    print("\n--- DANH SÁCH HỌC VIÊN ---")
    for i in range(len(student_list)):
        st = student_list[i]
        # Định dạng chuỗi :< để căn lề cho thẳng cột
        print(f'{i + 1}. Mã: {st["student_id"]:<5} | Tên: {st["name"]:<18} | Toán: {st["math_score"]:<4} | Anh: {st["english_score"]:<4}')


def add_student(student_list):
    """Chức năng 2: Thêm học viên mới (Có xử lý bẫy trùng mã và tên rỗng)."""
    print("\n--- THÊM HỌC VIÊN MỚI ---")
    
    # Bẫy 1 & Chuẩn hóa: Kiểm tra trùng mã học viên
    while True:
        id_input = input('Nhập mã học viên (vd: RA003): ').upper().strip()
        if not id_input:
            print("Mã học viên không được để trống!")
            continue
        if find_student_by_id(student_list, id_input) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác! (Bẫy trùng mã)")
        else:
            break

    # Bẫy 4: Kiểm tra tên học viên rỗng
    while True:
        name_input = input('Nhập tên học viên: ').strip().title()
        if name_input == "":
            print("Tên học viên không được để trống hoặc chỉ chứa khoảng trắng!")
        else:
            break

    # Nhập và kiểm tra điểm Toán
    while True:
        math_input = input('Nhập điểm môn Toán: ')
        score_math = validate_score(math_input)
        if score_math is not None:
            break
        print('Điểm không hợp lệ, phải là số từ 0 đến 10! Vui lòng nhập lại.')

    # Nhập và kiểm tra điểm Anh
    while True:
        english_input = input('Nhập điểm môn Anh: ')
        score_english = validate_score(english_input)
        if score_english is not None:
            break
        print('Điểm không hợp lệ, phải là số từ 0 đến 10! Vui lòng nhập lại.')

    # Thêm dictionary mới vào danh sách
    student_list.append({
        "student_id": id_input, 
        "name": name_input, 
        "math_score": score_math, 
        "english_score": score_english
    })
    print("Thêm học viên thành công!")


def update_score(student_list):
    """Chức năng 3: Cập nhật điểm thi theo mã học viên."""
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    id_input = input('Nhập mã học viên cần cập nhật điểm: ').upper().strip()
    
    index = find_student_by_id(student_list, id_input)
    
    if index == -1:
        print(f"Không tìm thấy học viên mang mã [{id_input}]!")
        return

    print(f"Tìm thấy học viên: {student_list[index]['name']}")
    
    # Nhập điểm Toán mới
    while True:
        math_input = input('Nhập điểm Toán mới: ')
        score_math = validate_score(math_input)
        if score_math is not None:
            student_list[index]["math_score"] = score_math
            break
        print('Điểm không hợp lệ, phải là số từ 0 đến 10! Vui lòng nhập lại.')

    # Nhập điểm Anh mới
    while True:
        english_input = input('Nhập điểm Anh mới: ')
        score_english = validate_score(english_input)
        if score_english is not None:
            student_list[index]["english_score"] = score_english
            break
        print('Điểm không hợp lệ, phải là số từ 0 đến 10! Vui lòng nhập lại.')
        
    print(f"Cập nhật điểm thành công cho học viên {id_input}!")


def evaluate_students(student_list):
    """Chức năng 4: Đánh giá học lực của toàn bộ học viên."""
    if len(student_list) == 0:
        print('Danh sách trống, không thể đánh giá.')
        return

    print("\n--- KẾT QUẢ ĐÁNH GIÁ HỌC LỰC ---")
    for st in student_list:
        # Tính điểm trung bình
        avg_score = (st["math_score"] + st["english_score"]) / 2
        # Lấy xếp loại từ hàm phụ trợ
        rank = get_rank(avg_score)
        print(f'Mã: {st["student_id"]:<5} | Tên: {st["name"]:<18} | ĐTB: {avg_score:<5.2f} | Xếp loại: {rank}')


# ==============================================================================
# VÒNG LẶP ĐIỀU HƯỚNG CHÍNH (MAIN FLOW)
# ==============================================================================

while True:
    print("""
==== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY ====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
==================================================""")
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    match choice:
        case '1':
            display_students(students)
        case '2':
            add_student(students)
        case '3':
            update_score(students)
        case '4':
            evaluate_students(students)
        case '5':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            # Bẫy 3: Nhập sai lựa chọn menu
            print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")