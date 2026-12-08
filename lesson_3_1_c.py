while True:
    n = input("Nhập số nguyên n: ").strip()

    if n.isascii() and n.isdigit() and 0 <= int(n) <= 255:
        n = int(n)
        break
    else: 
        print("Dữ liệu không hợp lệ, vui lòng nhập lại!")

bits = ""
while n > 0:
    bits = str(n % 2) + bits
    n = n // 2

if bits == "":
    bits = "0"
while len(bits) < 8:
    bits = "0" + bits
print("số nhị phân: ", bits)