U = set(range(1, 31))
A = set()
B = set()

for x in U:
    if x % 3 == 0:
        A.add(x)
    if x % 5 == 0:
        B.add(x)

print("A =", sorted(A))
print("B =", sorted(B))
print("|A|, |B| =", len(A), "va", len(B))
print("Hop (A | B) =", sorted(A | B), "-> So phan tu:", len(A | B))
print("Giao (A & B) =", sorted(A & B))
print("A - B =", sorted(A - B), "->", len(A - B), "phan tu")
print("B - A =", sorted(B - A))
print("Hieu doi xung (A ^ B) =", sorted(A ^ B), "-> So phan tu:", len(A ^ B))
print("Bu cua A (U - A) =", sorted(U - A), "-> So phan tu:", len(U - A))
