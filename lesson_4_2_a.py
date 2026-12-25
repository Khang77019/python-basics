NOTES = (100000, 50000, 20000, 10000, 5000, 2000, 1000)

def split_boxes(quantity, box_size = 12):
    so_thung = quantity // box_size
    so_le = quantity % box_size
    return so_thung, so_le

def count_notes(amount, note):
    so_to = amount // note
    tien_con_lai = amount % note 
    return so_to, tien_con_lai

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
        print("sai rồi, vui lòng nhập từ ", low, "đén ", high)

def main():
    so_luong = ask_whole_number("Nhập số lượng (1 - 10000): ", 1,10000)
    tien_thoi = ask_whole_number("Nhập tiền thối ( 0 - 10000000): ",0,10000000)

    thung , le = split_boxes(so_luong)
    print(f"{thung} thùng, {le} cái lẻ.")

    if tien_thoi == 0:
        print("không cần thối")
        return

    con_lai = tien_thoi
    for note in NOTES:
        so_to, tien_sau = count_notes(con_lai, note)
        if so_to >= 1:
            print(f"{so_to} x {note}")
        con_lai = tien_thoi
    print(f"Lẻ: {con_lai}")

if __name__ == "__main__":
    main()

assert split_boxes(30) == (2, 6)
assert split_boxes(30, 10) == (3, 0)
assert split_boxes(5) == (0, 5)
assert count_notes(38000, 20000) == (1, 18000)
assert count_notes(1500, 2000) == (0, 1500)
assert count_notes(250000, 100000) == (2, 50000)