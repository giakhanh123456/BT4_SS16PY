import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def menu():
    print("===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("==================================================")

def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for i, rec in enumerate(records, 1):
        parts = rec.split("-")
        patient_id, name, year, diagnosis = parts
        print(f"{i}. [{patient_id}] {name:<15} | Năm sinh: {year} | Chẩn đoán: {diagnosis}")
    print("--------------------------------------------------------------------------")

def find_patient_index(records, patient_id):
    pid = patient_id.strip().upper()
    for i, rec in enumerate(records):
        if rec.startswith(pid):
            return i
    return -1

def add_patient(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not patient_id:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
    name = input("Nhập tên bệnh nhân: ").strip().replace("-", " ")
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return
    name = " ".join(name.split()).title()
    current_year = datetime.datetime.now().year
    while True:
        year = input("Nhập năm sinh: ").strip()
        if not year.isdigit():
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        year_int = int(year)
        if year_int < 1900 or year_int > current_year:
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        break
    diagnosis = input("Nhập chẩn đoán: ").strip().replace("-", " ")
    if not diagnosis:
        print("Chẩn đoán không được để trống!")
        return
    diagnosis = diagnosis.capitalize()
    new_record = f"{patient_id}-{name}-{year}-{diagnosis}"
    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu lưu:", new_record)

def update_diagnosis(records):
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    index = find_patient_index(records, patient_id)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id.upper()}!")
        return
    parts = records[index].split("-")
    pid, name, year, old_diagnosis = parts
    print(f"\nTìm thấy bệnh nhân: {name}")
    print(f"Chẩn đoán hiện tại: {old_diagnosis}")
    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().replace("-", " ")
    if not new_diagnosis:
        print("Chẩn đoán mới không được để trống!")
        return
    new_diagnosis = new_diagnosis.capitalize()
    parts[3] = new_diagnosis
    records[index] = "-".join(parts)
    print("Cập nhật chẩn đoán thành công!")
    print("Dữ liệu mới:", records[index])

def generate_age_report(records):
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.datetime.now().year
    tre_em = truong_thanh = cao_tuoi = 0
    for rec in records:
        parts = rec.split("-")
        year = int(parts[2])
        age = current_year - year
        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")

while True:
    menu()

    choice = input("Chọn chức năng (1-5): ")
    if not choice.isdigit() or not (1 <= int(choice) <= 5):
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
        continue
    choice = int(choice)
    if choice == 1:
        display_records(patient_records)
    elif choice == 2:
        add_patient(patient_records)
    elif choice == 3:
        update_diagnosis(patient_records)
    elif choice == 4:
        generate_age_report(patient_records)
    elif choice == 5:
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break