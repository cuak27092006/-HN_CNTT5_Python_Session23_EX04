from utils.score_utils import calculate_average, classify_student
from datetime import datetime
from colorama import Fore

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")

    for i, r in enumerate(records, start=1):
        avg = calculate_average(r["scores"])
        level = classify_student(avg)

        print(f"{i}. [{r['student_id']}] {r['name']} | "
              f"Điểm: {r['scores']} | ĐTB: {avg:.2f} - {level}")

    print("---------------------------------")


def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)
    passed = 0

    for r in records:
        avg = calculate_average(r["scores"])
        if avg >= 5:
            passed += 1

    failed = total - passed

    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write("BÁO CÁO HỌC TẬP\n")
        f.write(f"Thời gian: {datetime.now()}\n")
        f.write(f"Tổng SV: {total}\n")
        f.write(f"Đạt: {passed}\n")
        f.write(f"Chưa đạt: {failed}\n")

    print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt")