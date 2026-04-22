# Bài 1: Quản lý danh sách chi tiêu

def nhap_danh_sach():
    danh_sach = []
    n = int(input("Nhập số món hàng: "))
    for i in range(n):
        print(f"\nMón hàng thứ {i + 1}:")
        ten = input("Nhập tên món hàng: ")
        gia = float(input("Nhập giá tiền: "))
        danh_sach.append({"ten": ten, "gia": gia})
    return danh_sach

def tinh_tong_tien(danh_sach):
    tong = 0
    for mon in danh_sach:
        tong += mon["gia"]
    return tong

def tim_mon_dat_nhat(danh_sach):
    dat_nhat = danh_sach[0]
    for mon in danh_sach:
        if mon["gia"] > dat_nhat["gia"]:
            dat_nhat = mon
    return dat_nhat

def ghi_file(danh_sach, tong_tien, mon_dat_nhat):
    with open("chi_tieu.txt", "w", encoding="utf-8") as f:
        f.write("DANH SÁCH CHI TIÊU\n")
       
        for mon in danh_sach:
            f.write(f"Tên: {mon['ten']}, Giá: {mon['gia']} VND\n")
        f.write("\n")
        f.write(f"Tổng số tiền: {tong_tien} VND\n")
        f.write(f"Món hàng đắt nhất: {mon_dat_nhat['ten']} - {mon_dat_nhat['gia']} VND\n")

danh_sach = nhap_danh_sach()
tong_tien = tinh_tong_tien(danh_sach)
mon_dat_nhat = tim_mon_dat_nhat(danh_sach)

print("\nTổng số tiền:", tong_tien, " VND")
print("Món hàng đắt nhất:", mon_dat_nhat["ten"], "-", mon_dat_nhat["gia"], " VND")

ghi_file(danh_sach, tong_tien, mon_dat_nhat)
print("Xuất kết quả ra file chi_tieu.txt")