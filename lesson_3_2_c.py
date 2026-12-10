while True:
    bits = input("Nhập chuỗi nhị phân: ").strip()
    valid = True
    for ch in bits:
        if ch != "0" and ch != "1":
            valid = False
            break

    if 1 <= len(bits) <= 16 and valid:
        break
    else:
        print("Dữ liệu không hợp lệ, vui lòng nhập lại!")