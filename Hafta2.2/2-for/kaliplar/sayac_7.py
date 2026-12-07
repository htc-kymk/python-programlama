# ============================================================
# 2.1 Kalıp 2: Sayaç  (PDF Bölüm 2.1)
# Soru: "Kaç tane?"  Önce: adet = 0   İçinde: if ...: adet = adet + 1
# ============================================================

adet = 0

for sayi in range(1, 101):
    if sayi % 7 == 0:          # 7'ye tam bölünüyor mu? (kalan 0)
        adet = adet + 1

print(f"1-100 arasında 7'ye bölünen {adet} sayı var.")

# Beklenen: 14   (7, 14, ..., 98 -> 98 / 7 = 14)
# Toplayıcıdan farkı: 1 ekliyoruz (sayıyı değil) ve yalnızca koşul doğruysa.
