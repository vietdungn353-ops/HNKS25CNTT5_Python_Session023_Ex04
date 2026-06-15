import sys
from data.students import student_records
from utils.string_utils import normalize_student_names
from utils.random_utils import generate_assignment_code
from reports.report_generator import display_student_scores, export_learning_report

def show_menu():
    print("\n===== HE THONG TIEN ICH HOC TAP RIKKEI ACADEMY =====")
    print("1. Xem danh sach sinh vien va diem trung binh")
    print("2. Chuan hoa ten sinh vien")
    print("3. Sinh ma bai tap ngau nhien")
    print("4. Xuat bao cao hoc tap")
    print("5. Thoat chuong trinh")
    print("====================================================")

def main():
    while True:
        show_menu()
        choice = input("Chon chuc nang (1-5): ").strip()
        
        if choice == "1":
            display_student_scores(student_records)
        elif choice == "2":
            if not student_records:
                print("He thong chua co du lieu sinh vien.")
            else:
                print("--- CHUAN HOA TEN SINH VIEN ---")
                normalize_student_names(student_records)
                for r in student_records:
                    print(f"{r['student_id']}: {r['name']}")
                print("Da chuan hoa toan bo ten sinh vien.")
        elif choice == "3":
            print("--- SINH MA BAI TAP ---")
            code = generate_assignment_code()
            print(f"Ma bai tap cua ban la: {code}")
        elif choice == "4":
            export_learning_report(student_records)
        elif choice == "5":
            print("Cam on ban da su dung he thong!")
            sys.exit()
        else:
            print("Chuc nang khong hop le. Vui long chon tu 1 den 5.")

if __name__ == "__main__":
    main()