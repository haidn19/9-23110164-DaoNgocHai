# Bài 3: Công cụ chuyển đổi đơn vị và tiền tệ

def doi_c_sang_f(c):
    return c * 9 / 5 + 32

def doi_f_sang_c(f):
    return (f - 32) * 5 / 9

def doi_usd_sang_vnd(usd, ti_gia=25000):
    return usd * ti_gia

def doi_vnd_sang_usd(vnd, ti_gia=25000):
    return vnd / ti_gia

while True:
    print("\n===== MENU =====")
    print("1. Đổi từ độ C sang độ F")
    print("2. Đổi từ độ F sang độ C")
    print("3. Đổi từ USD sang VND")
    print("4. Đổi từ VND sang USD")
    print("0. Thoát")

    lua_chon = input("Chọn chức năng: ")

    try:
        if lua_chon == "1":
            c = float(input("Nhập độ C: "))
            print("Kết quả:", doi_c_sang_f(c), "độ F")

        elif lua_chon == "2":
            f = float(input("Nhập độ F: "))
            print("Kết quả:", doi_f_sang_c(f), "độ C")

        elif lua_chon == "3":
            usd = float(input("Nhập số USD: "))
            print("Kết quả:", doi_usd_sang_vnd(usd), "VND")

        elif lua_chon == "4":
            vnd = float(input("Nhập số VND: "))
            print("Kết quả:", doi_vnd_sang_usd(vnd), "USD")

        elif lua_chon == "0":
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ!")

    except ValueError:
        print("Lỗi: Bạn phải nhập số, không được nhập chữ.")