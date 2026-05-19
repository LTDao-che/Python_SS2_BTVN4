# ==========================================
# KHỐI 1: THU THẬP DỮ LIỆU & ÉP KIỂU
# ==========================================
print("=== HỆ THỐNG SÀNG LỌC TIỀN PHẪU THUẬT ===")

patient_age = int(input("Nhập tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập chỉ số đường huyết (mg/dL): "))


# ==========================================
# KHỐI 2: XỬ LÝ BẪY DỮ LIỆU ÂM (EDGE CASES)
# ==========================================
# Chỉ cần một trong các chỉ số nhỏ hơn 0 là dữ liệu sai hoàn toàn
if patient_age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("\n[LỖI] Dữ liệu nhập vào không hợp lệ! Chỉ số y tế không thể là số âm.")
    exit()  # Dừng chương trình ngay lập tức


# ==========================================
# KHỐI 3: XỬ LÝ LOGIC Y KHOA LỒNG NHAU (NESTED IF)
# ==========================================
print("\n--- KẾT QUẢ ĐÁNH GIÁ LÂM SÀNG ---")

# Tầng 1: Kiểm tra Tuổi (Phải dưới 75)
if patient_age < 75:

    # Tầng 2: Tuổi đạt, kiểm tra tiếp Huyết áp (Từ 90 đến 140)
    if 90 <= systolic_bp <= 140:

        # Tầng 3: Huyết áp đạt, kiểm tra nốt Đường huyết (Dưới 150)
        if blood_sugar < 150:
            # Vượt qua cả 3 tầng lọc thành công
            print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

        else:
            # Thất bại ở tầng Đường huyết
            print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Chỉ số đường huyết vượt ngưỡng an toàn (< 150 mg/dL).")

    else:
        # Thất bại ở tầng Huyết áp
        print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
        print("Lý do: Huyết áp tâm thu nằm ngoài khoảng an toàn (90 - 140 mmHg).")

else:
    # Thất bại ngay từ tầng Tuổi
    print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
    print("Lý do: Bệnh nhân vượt quá độ tuổi phẫu thuật an toàn (< 75 tuổi).")

print("---------------------------------")