
# Ham Chuc Nang 1
def display_grades(book):
    print("--- BANG DIEM HOC SINH ---")
    print(f"{"Ma SV":<5} | {"Ten Hoc Sinh":<25} | {"Diem Toan":<9} | {"Diem Anh":<8} | {"DTB"}")
    print("-"*80)
    for student in book:
        math_score,english_score = student["info"]
        print(f"{student["id"]:<5} | {student["name"]:<25} | {math_score:<9.1f} | {english_score:<8.1f} | {(math_score+english_score)/2:.2f}")
    print("-"*80)

# Ham Chuc Nang 2
def add_student(book):
    print("\n--- THÊM HỒ SƠ HỌC SINH MỚI ---")

    while True:
        id_new = input("Nhap ma hoc sinh moi: ").strip().upper()
        if not id_new:
            print("Lỗi: Mã học sinh không được để trống!")
            continue

        is_exist = False
        for student in book:
            if student["id"] == id_new:
                is_exist=True
                break
        
        if is_exist:
            print(f"Lỗi: Mã học sinh {id_new} đã tồn tại! Vui lòng nhập mã khác.")
            continue
        else:
            break
    
    while True:
        name_input = input("Nhap vao ten hoc sinh: ").strip()
        if not name_input:
            print("Vui long ten ko duoc de trong!")
            continue
        else:
            name_new = " ".join(name_input.split()).title()
            break

    while True:
        math_input = input("Nhập điểm Toán (0-10): ").strip()
        math_clean = math_input.replace(".", "", 1)
        if (not math_clean.isdigit()) or (math_input == ""):
            print("Lỗi: Điểm số phải là một số hợp lệ!")
            continue
        math_score = float(math_input)
        if math_score < 0 or math_score > 10:
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
            continue
        break
        
    while True:
        english_input = input("Nhập điểm Anh (0-10): ").strip()
        english_clean = english_input.replace(".", "", 1)
        if (not english_clean.isdigit()) or (english_input == ""):
            print("Lỗi: Điểm số phải là một số hợp lệ!")
            continue
        english_score = float(english_input)
        if english_score < 0 or english_score > 10:
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
            continue
        break

    student = {
        "id": id_new,
        "name": name_new,
        "info": (math_score, english_score)
    }
    book.append(student)
    print(f"Thành công: Đã thêm học sinh {id_new} vào hệ thống!")

# Ham chuc nang 3
def update_scores(book):
    print("\n--- CẬP NHẬT ĐIỂM SỐ ---")
    if not book:
        print("Danh sách học sinh trống, không thể cập nhật!")
        return
    search_id = input("Nhap vao ma hoc sinh can cap nhat: ").strip().upper()

    target_student = None
    for student in book:
        if student["id"] == search_id:
            target_student = student
            break

    if target_student is None:
        print(f"Lỗi: Không tìm thấy học sinh có mã {search_id} trong hệ thống!")
        return 
    print(f"-> Đang cập nhật điểm cho học sinh: {target_student['name']}")

    while True:
        math_input = input("Nhập điểm Toán mới: ").strip()
        math_clean = math_input.replace(".", "", 1)
        if (not math_clean.isdigit()) or (math_input == ""):
            print("Lỗi: Điểm số phải là một số hợp lệ!")
            continue
        math_score = float(math_input)
        if math_score < 0 or math_score > 10:
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
            continue
        break
        
    while True:
        english_input = input("Nhập điểm Anh mới: ").strip()
        english_clean = english_input.replace(".", "", 1)
        if (not english_clean.isdigit()) or (english_input == ""):
            print("Lỗi: Điểm số phải là một số hợp lệ!")
            continue
        english_score = float(english_input)
        if english_score < 0 or english_score > 10:
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
            continue
        break

    target_student["info"] = (math_score, english_score)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {search_id}!")

# Ham chuc nang 4
def delete_student(book):
    print("\n--- XÓA HỒ SƠ HỌC SINH ---")
    if not book == 0:
        print("Danh sách học sinh trống, không thể xóa!")
        return
        
    search_id = input("Nhập mã học sinh cần xóa: ").strip().upper()
    
    target_student = None
    for student in book:
        if student["id"] == search_id:
            target_student = student
            break
            
    if target_student is None:
        print(f"Lỗi: Không tìm thấy học sinh có mã {search_id} trong hệ thống!")
    else:
        book.remove(target_student)
        print(f"Thành công: Đã xóa hồ sơ học sinh {search_id} khỏi hệ thống!")

# Ham in menu
def main():
    grade_book = [
        {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
        {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
    ]
    
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_grades(grade_book)
        elif choice == "2":
            add_student(grade_book)
            print
        elif choice == "3":
            update_scores(grade_book)
            print
        elif choice == "4":
            delete_student(grade_book)
            print
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại số từ 1 đến 5!")

main()