def discount_amount(subtotal, percent):
    return subtotal * percent // 100

def shipping_fee(after_discount, is_member):
    if (is_member and after_discount >= 300_000) or after_discount >= 1_000_000:
        return 0
    return 30_000

def total_to_pay(subtotal, percent, is_member):
    discount = discount_amount(subtotal, percent)
    after_discount = subtotal - discount
    fee = shipping_fee(after_discount, is_member)
    return after_discount + fee

# 12 ca kiểm tra assert
assert discount_amount(620000, 7) == 43400
assert discount_amount(107331, 2) == 2146
assert shipping_fee(576600, True) == 0
assert shipping_fee(160000, False) == 30000
assert shipping_fee(300000, True) == 0
assert shipping_fee(299999, True) == 30000
assert shipping_fee(999999, False) == 30000
assert shipping_fee(1000000, False) == 0
assert total_to_pay(620000, 7, True) == 576600
assert total_to_pay(160000, 0, False) == 190000
assert total_to_pay(1075268, 7, False) == 1000000                                                                                         
assert total_to_pay(1075267, 7, False) == 1029999
print("Tất cả kiểm tra đạt")
