print("=== HỆ THỐNG TIẾP NHẬN SỐ LIỆU NHÂN SỰ MỚI ===")

while True:
    try:
        user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
        num_employees = int(user_input)

        if num_employees <= 0:
            print("[LỖI NGHIỆP VỤ]: Số lượng nhân sự mới không được nhỏ hơn hoặc bằng 0!")
            print("-> Yêu cầu nhập lại để phòng IT có số liệu cấu hình thiết bị.\n")
            continue

        print(f"\n[XÁC NHẬN]: Ghi nhận thành công! Có {num_employees} nhân sự mới.")
        print("-> Dữ liệu đã được đồng bộ sang phòng IT để cấp phát laptop và email.")
        break

    except ValueError:
        print("[LỖI ĐỊNH DẠNG]: Dữ liệu nhập vào phải là một số nguyên hợp lệ! Vui lòng thử lại.\n")

print("==============================================================================")
print("Chương trình hoàn thành nhiệm vụ và tự động đóng.")