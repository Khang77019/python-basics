p_text = input("Nhap gia tri p (co/khong): ").strip().lower()
q_text = input("Nhap gia tri q (co/khong): ").strip().lower()

if (p_text != "co" and p_text != "khong") or \
    (q_text != "co" and q_text != "khong"):
    print(" Du lieu khong hop le! chi duoc nhap co hoac khong.")
else: 
    p = p_text == "co"
    q = q_text == "co"
    print("\n--- KẾT QUẢ ---")
    print("p AND q:", p and q)
    print("p OR q:", p or q)
    print("p -> q:", (not p) or q)
    print("p <-> q:", p == q)
    print("p XOR q:", p != q)