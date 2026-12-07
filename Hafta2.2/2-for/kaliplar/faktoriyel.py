# ============================================================
# 2.1 Toplayıcı kalıbı, çarpma ile: faktöriyel  (PDF Bölüm 2.1)
# Tek fark başlangıç: çarpımda kutu 0 değil 1 ile başlar.
# ============================================================

n = int(input("Kaçın faktöriyeli? "))
carpim = 1

for i in range(1, n + 1):       # n de dahil olsun diye n + 1
    carpim = carpim * i

print(f"{n}! = {carpim}")

# İz tablosu (n = 5):
# Tur | i | carpim (önce) | carpim (sonra)
#  1  | 1 |      1        | 1 x 1 = 1
#  2  | 2 |      1        | 1 x 2 = 2
#  3  | 3 |      2        | 2 x 3 = 6
#  4  | 4 |      6        | 6 x 4 = 24
#  5  | 5 |     24        | 24 x 5 = 120
# Test: 5 -> 120, 0 -> 1 (döngü hiç dönmez, 0! = 1 zaten doğru)
