thanh_vien_text = input("ban co phai thanh vien khong (co/khong)?: ")
thanh_vien_text = thanh_vien_text.strip().lower()
if thanh_vien_text != "co" and thanh_vien_text != "khong":
    print("du lieu khong hop le, chi nhap co hoac khong")
else: 
    thanh_vien = thanh_vien_text == "co"
    tong_tien_text = input("nhap tong tien don hang: ").strip()
    if not tong_tien_text.isdigit():
        print("tong tien khong hop le, vui long nhap tong tien khong am ")
    else:
        tong_tien = int(tong_tien_text)
        mien_phi = (thanh_vien and tong_tien >= 300000) or tong_tien >= 1000000
        if mien_phi:
            print("don hang duoc mien phi van chuyen. ")
        else:
            print("Đơn hàng không được miễn phí vận chuyển.")