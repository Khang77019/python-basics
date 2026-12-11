U = set(range(1, 13))
A = {2, 4, 6, 8, 10, 12}
B = {3, 6, 9, 12}

print("A | B =", sorted(A | B))
print("A & B =", sorted(A & B))
print("A - B =", sorted(A - B))
print("B - A =", sorted(B - A))
print("A'    =", sorted(U - A))
print("A ^ B =", sorted(A ^ B))
print("Bao ham - loai tru:", len(A | B) == len(A) + len(B) - len(A & B))
print("Luat De Morgan:    ", (U - (A | B)) == ((U - A) & (U - B)))
