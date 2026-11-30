so_thung = input("Nhap so thung: ")
so_xe = input("Nhap so xe: ")
if so_thung.isdigit() and so_xe.isdigit():
    a = int(so_thung)
    b = int(so_xe)
    if b > 0:
        print("so thung moi xe nhan duoc la: ", a // b)
        print("so thung du la: ", a % b)
    else:
        print("so xe phai lon hon 0")
else: 
    print("du lieu khong hop le") 