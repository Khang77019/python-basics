attemt = 0
while True:
    attemt = attemt + 1
    n = input("Mời nhập vào giá trị n: ").strip()
    if n.isdigit() and n.isascii():
        n = int(n)
        if 1 <= n <= 1000:
            print("dữ liệu hợp lệ")
            break
        else:
            print("Mời nhập lại, chỉ nhận từ 1 đến 1000 ")
            
print(n, "sau", attemt , "lần")