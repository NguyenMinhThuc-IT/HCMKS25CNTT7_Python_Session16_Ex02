yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription: list) -> list:
    """Sao chép đơn thuốc cũ sang ngày mới độc lập,

    chuẩn hóa tên thuốc theo quy định và thêm thuốc mới.
    """
    # FIX LỖI 1: Tạo bản sao độc lập bằng .copy(), không chung vùng nhớ với list cũ
    new_prescription = old_prescription.copy()

    # FIX LỖI 2: Gán lại chuỗi đã thay thế vào đúng vị trí index 0 của List mới
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")

    # Thêm thuốc mới cho ngày hôm nay (chỉ ảnh hưởng đến new_prescription)
    new_prescription.append("Oresol")

    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

# Hiển thị kết quả ra Console
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)