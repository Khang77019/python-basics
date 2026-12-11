U = {"An", "Bình", "Chi", "Dũng", "Em", "Giang", "Hà", "Khoa"}
M = {"An", "Bình", "Chi", "Dũng"}      # mua sữa
S = {"Bình", "Dũng", "Em"}             # mua xúc xích
J = {"Chi", "Em", "Giang"}             # mua nước ép

ca_sua_va_xuc_xich = M & S
chi_mua_sua = M - S
it_nhat_mot = M | S | J
khong_mua_gi = U - (M | S | J)
mua_ca_ba = M & S & J
chi_mua_nuoc_ep = J - (M | S)
jaccard_M_S = len(M & S) / len(M | S)

print("1. Mua ca sua va xuc xich:", sorted(ca_sua_va_xuc_xich))
print("2. Chi mua sua:", sorted(chi_mua_sua))
print("3. Mua it nhat mot mon:", len(it_nhat_mot), "nguoi ->", sorted(it_nhat_mot))
print("4. Khong mua gi:", sorted(khong_mua_gi))
print("5. Mua ca ba:", mua_ca_ba)
print("6. Chi mua nuoc ep:", sorted(chi_mua_nuoc_ep))
print("7. Do giong nhau Jaccard(M, S):", jaccard_M_S)
