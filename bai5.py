# Bài 5: Tạo báo cáo bán hàng đơn giản
import matplotlib.pyplot as plt

so_luong_ban = {
    "Laptop": 10,
    "Mouse": 50,
    "Keyboard": 30
}
don_gia = {
    "Laptop": 15000000,
    "Mouse": 200000,
    "Keyboard": 500000
}
print("=== BÁO CÁO BÁN HÀNG ===")
tong_doanh_thu = 0
for mat_hang in so_luong_ban:
    doanh_thu = so_luong_ban[mat_hang] * don_gia[mat_hang]
    tong_doanh_thu += doanh_thu
    print(f"{mat_hang}: Số lượng bán = {so_luong_ban[mat_hang]}, Doanh thu = {doanh_thu} VND")

print("Tổng doanh thu toàn bộ đơn hàng:", tong_doanh_thu, "VND")

ten_mat_hang = list(so_luong_ban.keys())
so_luong = list(so_luong_ban.values())

plt.bar(ten_mat_hang, so_luong)
plt.title("Biểu đồ số lượng sản phẩm đã bán")
plt.xlabel("Mặt hàng")
plt.ylabel("Số lượng")
plt.show()