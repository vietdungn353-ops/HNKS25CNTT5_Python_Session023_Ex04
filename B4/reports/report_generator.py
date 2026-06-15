from datetime import datetime
import colorama
from utils.score_utils import calculate_average, classify_student

colorama.init(autoreset=True)

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for index, record in enumerate(records, start=1):
        student_id = record.get("student_id")
        name = record.get("name")
        scores = record.get("scores", [])
        avg = calculate_average(scores)
        classification = classify_student(avg)
        print(f"{index}. [{student_id}] {name:<15} | Điểm: {scores} | ĐTB: {avg:.2f} - {classification}")
    print("---------------------------------")

def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    
    total_students = len(records)
    passed_students = 0
    failed_students = 0
    
    for record in records:
        scores = record.get("scores", [])
        avg = calculate_average(scores)
        if avg >= 5.0:
            passed_students += 1
        else:
            failed_students += 1
            
    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_students}")
    print(f"Số sinh viên cần cải thiện: {failed_students}")
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open("learning_report.txt", "w", encoding="utf-8") as f:
            f.write("BÁO CÁO HỌC TẬP\n")
            f.write(f"Thời gian tạo: {now}\n")
            f.write("-----------------------------\n")
            f.write(f"Tổng số sinh viên: {total_students}\n")
            f.write(f"Số sinh viên đạt yêu cầu (ĐTB >= 5.0): {passed_students}\n")
            f.write(f"Số sinh viên cần cải thiện (ĐTB < 5.0): {failed_students}\n")
            f.write("-----------------------------\n")
            f.write("Chi tiết:\n")
            for r in records:
                avg = calculate_average(r.get("scores", []))
                cls = classify_student(avg)
                f.write(f"- [{r.get('student_id')}] {r.get('name')}: ĐTB {avg:.2f} ({cls})\n")
                
        print(colorama.Fore.GREEN + "Đã xuất báo cáo ra file learning_report.txt")
    except Exception as e:
        print(colorama.Fore.RED + f"Lỗi ghi file: {e}")