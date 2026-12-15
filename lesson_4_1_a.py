def is_whole_number(text, low, high):
    if not (text.isascii() and text.isdigit()):
        return False
    if len(text) > 15:
        return False
    value = int(text)
    return low <= value <= high

# 11 ca assert kiểm tra hàm is_whole_number
assert is_whole_number("5", 1, 10) is True
assert is_whole_number("10", 1, 10) is True
assert is_whole_number("1", 1, 10) is True
assert is_whole_number("0", 1, 10) is False
assert is_whole_number("11", 1, 10) is False
assert is_whole_number("abc", 1, 10) is False
assert is_whole_number(" 5 ", 1, 10) is False
assert is_whole_number("-3", 1, 10) is False
assert is_whole_number("²", 1, 10) is False
assert is_whole_number("", 1, 10) is False
assert is_whole_number("1" * 5000, 1, 10) is False

def ask_whole_number(message, low, high):
    while True:
        raw = input(message)
        if is_whole_number(raw, low, high):
            return int(raw)
        print(f"Gia tri khong hop le! Vui long nhap so nguyen tu {low} den {high}.")

def line_total(price, quantity):
    return price * quantity

# Chương trình chính
price = ask_whole_number("Nhap don gia (1 - 10.000.000): ", 1, 10_000_000)
quantity = ask_whole_number("Nhap so luong (1 - 1000): ", 1, 1000)
total = line_total(price, quantity)
print("Thanh tien:", total)
