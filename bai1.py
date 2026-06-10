# (1) Phân tích lỗi
# Câu 1: Tại sao raw_diagnosis.strip() và raw_diagnosis.title() không thay đổi giá trị?
# - Vì String trong Python là immutable (bất biến). Các phương thức như strip(), title() trả về chuỗi mới,
#   nhưng không làm thay đổi chuỗi gốc. Nếu không gán lại, biến raw_diagnosis vẫn giữ nguyên.
#
# Câu 2: Để các hàm xử lý chuỗi phát huy tác dụng, ta cần gán lại:
#   raw_diagnosis = raw_diagnosis.strip()
#   raw_diagnosis = raw_diagnosis.title()
#
# Câu 3: extend() khi truyền vào một chuỗi sẽ coi chuỗi như một iterable,
#   và thêm từng ký tự riêng lẻ vào list. Vì vậy kết quả bị "vỡ vụn" thành 'v', 'i', 'E', 'm'...
#
# Câu 4: Để thêm nguyên vẹn một chuỗi vào list, ta phải dùng append() thay cho extend().
#
# => Giải pháp: Gán lại chuỗi sau khi chuẩn hóa, và dùng append() để thêm vào list.

# (2) Sửa code

# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa tên bệnh: xóa khoảng trắng thừa, viết hoa chữ cái đầu mỗi từ
    raw_diagnosis = raw_diagnosis.strip()
    raw_diagnosis = raw_diagnosis.title()
    # Thêm nguyên vẹn chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)
