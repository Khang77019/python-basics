count = 0
total = 0

while True:
    gia = input("Mời nhập vào giá món hàng: ").strip()
    if gia == "xong":
        break
    if gia.isdigit() and gia.isascii() and 1 <= int(gia) <= 10000000:
        n = int(gia) 
        print("dữ liệu hợp lệ ")

        total = total + n
        count = count + 1
    else:
        print("dữ liệu không hợp lệ, mời nhập lại: ")
        continue
    

print(count,"món"," tổng", total)
