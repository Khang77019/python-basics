while True:
    bits = input("Nhập chuỗi nhị phân: ").strip()
    if (1 <= len(bits) <= 16
            and bits.isascii()
            and all(ch == "0" or ch == "1" for ch in bits)):

        break

    else:
        print("Dữ liệu không hợp lệ, vui lòng nhập lại!")

ones = 0
for ch in bits:
    if ch == "1":
        ones = ones + 1

value = 0
for ch in bits:
    value = value * 2 + int(ch)

print("Chuỗi nhị phân:", bits)
print("Số bit 1:", ones)
print("Giá trị thập phân:", value)