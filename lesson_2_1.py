# PHẦN A
# ten_hang = " ban phim co "
# don_gia = 850000
# so_luong = 2
# ty_le_giam_gia = 0.15
# la_thanh_vien = True 

# print("ten hang ", ten_hang, "(", type(ten_hang).__name__, ")")
# print("don_gia:", don_gia, "(", type(don_gia).__name__, ")")
# print("so_luong:", so_luong, "(", type(so_luong).__name__, ")")
# print("ty_le_giam_gia:", ty_le_giam_gia, "(", type(ty_le_giam_gia).__name__, ")")
# print("la_thanh_vien:", la_thanh_vien, "(", type(la_thanh_vien).__name__, ")")

# PHẦN B
so_thu_nhat = input("Nhap so thu nhat: ")
so_thu_hai = input("Nhap so thu hai: ")
print("chua doi chieu", so_thu_nhat + so_thu_hai)
if so_thu_nhat.isdigit() and so_thu_hai.isdigit():
    a = int(so_thu_nhat)
    b = int(so_thu_hai)
    print("da doi kieu: ",a+b)
else:
    print("du lieu khong hop le: ")