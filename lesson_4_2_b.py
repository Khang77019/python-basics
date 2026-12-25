def cost_per_box(price_per_item, box_size=12):
    gia_mot_thung = price_per_item * box_size
    return gia_mot_thung

def wholesale_total(boxes, price_per_box, discount_percent=0):
    tam_tinh = boxes * price_per_box                  
    tien_giam = tam_tinh * discount_percent // 100    
    tong_tra = tam_tinh - tien_giam                   
    return tong_tra

def is_whole_number(text, low, high):
    if not text.isascii():                           
        return False
    if not text.isdigit():                            
        return False
    if len(text) > 18:                                
        return False

    so = int(text)
    if so < low or so > high:                         
        return False
    return True

def ask_whole_number(message, low, high):
    while True:
        chu_nhap = input(message)
        if is_whole_number(chu_nhap, low, high):
            return int(chu_nhap)
        print("Sai rồi! Vui lòng nhập số từ", low, "đến", high)

assert cost_per_box(8500) == 102000
assert cost_per_box(8500, 24) == 204000
assert wholesale_total(10, 102000) == 1020000
assert wholesale_total(10, 102000, 5) == 969000
assert wholesale_total(3, 102000, 10) == 275400
assert wholesale_total(boxes=3, price_per_box=102000, discount_percent=10) == 275400

def main():
    gia_sp = ask_whole_number("Nhập giá 1 sản phẩm (1 - 1000000): ", 1, 1000000)
    so_thung = ask_whole_number("Nhập số thùng (1 - 10000): ", 1, 10000)
    phan_tram_giam = ask_whole_number("Nhập % giảm (0 - 50): ", 0, 50)

    gia_thung = cost_per_box(gia_sp)
    tong_tien = wholesale_total(
        boxes=so_thung,
        price_per_box=gia_thung,
        discount_percent=phan_tram_giam,
    )

    print("Giá một thùng:", gia_thung)
    print("Tổng tiền sau giảm:", tong_tien)

if __name__ == "__main__":
    main()

