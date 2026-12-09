while True:
    n = input("Nhập số cần in bảng cửu chương: ").strip()
    if n.isascii() and n.isdigit() and 1 <= int(n) <= 12:
        n = int(n)
        break
    else:
        print("Dữ liệu không hợp lệ, mời nhập lại: ")
for i in range(1,11):
    print(f"{n} x {i} = {n * i}")