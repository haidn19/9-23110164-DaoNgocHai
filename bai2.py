# Bài 2: Xử lý chuỗi và chuẩn hóa dữ liệu

def chuan_hoa_ho_ten(ho_ten):
    # Xóa khoảng trắng thừa ở đầu, cuối và giữa các từ
    ho_ten = ho_ten.strip()
    tu = ho_ten.split()
    
    # Viết hoa chữ cái đầu mỗi từ
    ho_ten_moi = ""
    for x in tu:
        ho_ten_moi += x.capitalize() + " "
    
    return ho_ten_moi.strip()


def sap_xep_theo_ten(danh_sach):
    return sorted(danh_sach, key=lambda x: x.split()[-1])


# Chương trình chính
n = int(input("Nhập số lượng khách hàng: "))
danh_sach = []

for i in range(n):
    ho_ten = input(f"Nhập họ tên khách hàng thứ {i + 1}: ")
    ho_ten_chuan = chuan_hoa_ho_ten(ho_ten)
    danh_sach.append(ho_ten_chuan)

print("\nDanh sách sau khi chuẩn hóa:")
for ten in danh_sach:
    print(ten)

danh_sach_sap_xep = sap_xep_theo_ten(danh_sach)

print("\nDanh sách sau khi sắp xếp theo tên:")
for ten in danh_sach_sap_xep:
    print(ten)