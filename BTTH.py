# Nhập số lượng nhân viên
n = int(input("Nhập số lượng nhân viên: "))

# Duyệt từng nhân viên
for i in range(n):
    ten = input("\nNhập tên nhân viên: ")
    ngay_lam = int(input("Nhập số ngày làm: "))

    # Kiểm tra dữ liệu hợp lệ
    if ngay_lam < 0 or ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        continue

    # Kiểm tra nghỉ toàn bộ tháng
    if ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    # Hiển thị biểu đồ ngày làm việc
    print(f"{ten}: {'*' * ngay_lam}")

    # Thống kê mức độ làm việc
    if ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")