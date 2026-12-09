while True:
    n = input("Nhập số nguyên n: ").strip()
    if n.isdigit() and n.isascii() and 1 <= int(n) <= 1000:
        n = int(n)
        break
    else:
        print("Dữ liệu không hợp lệ, mời nhập lại: ")
        
tong_vong_lap = 0
for i in range(1, n + 1):
    tong_vong_lap = tong_vong_lap + i

tong_cong_thuc = n * (n + 1) // 2
if tong_vong_lap == tong_cong_thuc:
    print("Hai kết quả bằng nhau")
else:
    print("Hai kết quả không bằng nhau")

tong_chan = 0
for i in range(2, n + 1, 2):
    tong_chan = tong_chan + i

print("Tổng vòng lặp:", tong_vong_lap)
print("Tổng công thức:", tong_cong_thuc)
print("Tổng các số chẵn:", tong_chan)