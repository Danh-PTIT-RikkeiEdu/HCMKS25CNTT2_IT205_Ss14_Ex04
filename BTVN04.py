student_records = [
    {"student_id": "SV001", "name": "Nguyễn Văn A", "math": 8.5, "physics": 7.0, "chemistry": 9.0},
    {"student_id": "SV002", "name": "Trần Thị B", "math": 4.0, "physics": 5.5, "chemistry": 5.0},
    {"student_id": "SV003", "name": "Lê Văn C", "math": 9.5, "physics": 9.0, "chemistry": 8.5}
]


def calculate_average(student):
    return (student.get('math', 0.0) + student.get('physics', 0.0) + student.get('chemistry', 0.0)) / 3


def get_academic_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    if average_score >= 6.5:
        return "Khá"
    if average_score >= 5.0:
        return "Trung bình"
    return "Yếu"


def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    for student in records:
        avg = calculate_average(student)
        rank = get_academic_rank(avg)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg:.2f} | Học lực: {rank}")


def find_student_by_id(records, student_id):
    sid = student_id.strip().upper()
    for index, student in enumerate(records):
        if student.get('student_id', '').upper() == sid:
            return index
    return None


def validate_score_input(value):
    try:
        score = float(value)
    except Exception:
        return False
    if score < 0 or score > 10:
        return False
    return True


def update_student_score(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    student_id_input = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(records, student_id_input)
    if index is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id_input} trong hệ thống!")
        return
    student = records[index]
    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
    subject_choice = input().strip()
    subject_map = {'1': 'math', '2': 'physics', '3': 'chemistry'}
    if subject_choice not in subject_map:
        print("Lựa chọn môn không hợp lệ.")
        return
    subject_key = subject_map[subject_choice]
    while True:
        new_score_input = input("Nhập điểm mới: ").strip()
        if not validate_score_input(new_score_input):
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
            continue
        new_score = float(new_score_input)
        break
    student[subject_key] = new_score
    subject_name = 'Toán' if subject_key == 'math' else ('Lý' if subject_key == 'physics' else 'Hóa')
    print(f"Đã cập nhật điểm {subject_name} của sinh viên '{student['name']}' thành {new_score}.")


def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    total = len(records)
    pass_count = 0
    for student in records:
        avg = calculate_average(student)
        if avg >= 5.0:
            pass_count += 1
    fail_count = total - pass_count
    pass_percent = (pass_count / total) * 100 if total > 0 else 0.0
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_count} sinh viên (Chiếm {pass_percent:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {fail_count} sinh viên")


def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    best_student = None
    best_average = -1.0
    for student in records:
        avg = calculate_average(student)
        if avg > best_average:
            best_average = avg
            best_student = student
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f" Điểm Trung Bình: {best_average:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")


def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice not in {'1','2','3','4','5'}:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue
        if choice == '1':
            display_grades(student_records)
        elif choice == '2':
            update_student_score(student_records)
        elif choice == '3':
            generate_report(student_records)
        elif choice == '4':
            find_valedictorian(student_records)
        elif choice == '5':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break



main()
