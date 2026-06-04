er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]

def find_patient_index(patients, er_id):
    for i in range(len(patients)):
        if patients[i].split("|")[0] == er_id:
            return i
    return -1

def extract_vital_value(vital_string):
    return float(vital_string.split(":")[1])

def display_dashboard(patients):
    print("\n--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return

    for i, patient in enumerate(patients, 1):
        parts = patient.split("|")
        er_id = parts[0]
        name = parts[1]
        hr_val = parts[2].split(":")[1]
        temp_val = parts[3].split(":")[1]
        print(f"{i}. [{er_id}] {name:<17} | Nhịp tim: {hr_val:<3} bpm | Nhiệt độ: {temp_val} °C")
    print("-----------------------------------------------------------------")

def admit_patient(patients):
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    
    er_id = input("Nhập mã ER: ").strip().upper()
    if not er_id:
        print("\nMã ER không được để trống!")
        return
        
    if find_patient_index(patients, er_id) != -1:
        print("\nMã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()
    if not name:
        print("\nTên bệnh nhân không được để trống!")
        return

    while True:
        hr_in = input("Nhập nhịp tim HR: ").strip()
        if hr_in.replace(".", "", 1).isdigit() and float(hr_in) > 0:
            hr_str = f"HR:{hr_in}"
            break
        print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

    while True:
        temp_in = input("Nhập nhiệt độ TEMP: ").strip()
        if temp_in.replace(".", "", 1).isdigit() and float(temp_in) >= 36.5:
            temp_str = f"TEMP:{temp_in}"
            break
        print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")

    new_patient = "|".join([er_id, name, hr_str, temp_str])
    patients.append(new_patient)
    print("\nTiếp nhận ca cấp cứu mới thành công!")

def update_vitals(patients):
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")
    
    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()
    index = find_patient_index(patients, er_id)
    if index == -1:
        print("\nKhông tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    parts = patients[index].split("|")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Sinh hiệu hiện tại: {parts[2]} | {parts[3]}")
    print("Bạn muốn cập nhật:\n1. Nhịp tim HR\n2. Nhiệt độ TEMP")
    
    choice = input("Chọn loại sinh hiệu: ").strip()
    if choice == "1":
        while True:
            new_hr = input("Nhập nhịp tim mới: ").strip()
            if new_hr.replace(".", "", 1).isdigit() and float(new_hr) > 0:
                parts[2] = f"HR:{new_hr}"
                break
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
        print("\nCập nhật nhịp tim thành công!")
    elif choice == "2":
        while True:
            new_temp = input("Nhập nhiệt độ mới: ").strip()
            if new_temp.replace(".", "", 1).isdigit() and float(new_temp) >= 36.5:
                parts[3] = f"TEMP:{new_temp}"
                break
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        print("\nCập nhật nhiệt độ thành công!")
    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")
        return

    patients[index] = "|".join(parts)

def trigger_red_alert(patients):
    if not patients:
        print("\nKhoa cấp cứu hiện đang trống.")
        return

    critical_patients = []
    for patient in patients:
        parts = patient.split("|")
        hr_val = extract_vital_value(parts[2])
        temp_val = extract_vital_value(parts[3])
        
        if hr_val > 100 or temp_val >= 39.0:
            critical_patients.append(patient)

    if not critical_patients:
        print("\n--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
    for i, patient in enumerate(critical_patients, 1):
        parts = patient.split("|")
        er_id = parts[0]
        name = parts[1]
        hr_val = parts[2].split(":")[1]
        temp_val = parts[3].split(":")[1]
        print(f"{i}. [{er_id}] {name:<17} | HR: {hr_val:<3} bpm | TEMP: {temp_val} °C | CẦN XỬ LÝ KHẨN CẤP")
    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(critical_patients)}")

def discharge_patient(patients):
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")
    
    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()
    if not er_id:
        print("\nMã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)
    if index != -1:
        removed_patient = patients.pop(index)
        name = removed_patient.split("|")[1]
        print(f"Đã chuyển khoa thành công cho bệnh nhân {name}!")
    else:
        print("\nKhông tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_dashboard(er_patients)
        elif choice == "2":
            admit_patient(er_patients)
        elif choice == "3":
            update_vitals(er_patients)
        elif choice == "4":
            trigger_red_alert(er_patients)
        elif choice == "5":
            discharge_patient(er_patients)
        elif choice == "6":
            print("\nKết thúc ca trực. Chúc bạn một ngày tốt lành!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-6!")
main()