# Bài 4: Trò chơi đoán số
import random

so_bi_mat = random.randint(1, 100)
so_luot_toi_da = 7
thang = False

print("=== TRÒ CHƠI ĐOÁN SỐ ===")
print("Máy đã chọn một số từ 1 đến 100.")
print("Bạn có tối đa 7 lượt để đoán.\n")

for luot in range(1, so_luot_toi_da + 1):
    try:
        du_doan = int(input(f"Lượt {luot} - Nhập số bạn đoán: "))
        if du_doan == so_bi_mat:
            print("Chúc mừng! Bạn đã đoán đúng.")
            print("Số lượt bạn đã dùng:", luot)
            thang = True
            with open("diem_cao.txt", "w", encoding="utf-8") as f:
                f.write(f"Số lượt đoán để chiến thắng: {luot}")
            print("Đã lưu kỷ lục vào file diem_cao.txt")
            break
        elif du_doan < so_bi_mat:
            print("Lớn hơn")
            if so_bi_mat % 2 == 0:
                print("Gợi ý: Số đó là số chẵn.")
            else:
                print("Gợi ý: Số đó là số lẻ.")
        else:
            print("Nhỏ hơn")
            if so_bi_mat % 2 == 0:
                print("Gợi ý: Số đó là số chẵn.")
            else:
                print("Gợi ý: Số đó là số lẻ.")
    except ValueError:
        print("Vui lòng nhập một số nguyên.")
if not thang:
    print("\nBạn đã hết lượt đoán.")
    print("Số đúng là:", so_bi_mat)