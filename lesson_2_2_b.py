don_gia = input("moi nhap don gia: ")
phan_tram_giam = input('moi nhap phan tram duọc giam: ')
if don_gia.isdigit() and phan_tram_giam.isdigit():
    price = int(don_gia)
    percent = int(phan_tram_giam)
    if percent >= 0 and percent <= 100:
        tien_giam = price * percent // 100
        tien_phai_tra = price - tien_giam
        print("Don gia:", don_gia, "dong")
        print("Phan tram giam:", phan_tram_giam, "%")
        print("Tien duoc giam:", tien_giam, "dong")
        print("Tien phai tra:", tien_phai_tra, "dong")
    else:
        print("percent phai tu 0 den 100 ")
else:
    print("du lieu khong hop le ")