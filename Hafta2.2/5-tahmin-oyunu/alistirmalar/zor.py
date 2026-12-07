# ============================================================
# Tahmin oyunu: ZOR alıştırma  (PDF Bölüm 5.3, alıştırma 5)
# Roller değişsin: siz 1-100 arası sayı tutun, bilgisayar bulsun.
# Fikir: her seferinde aralığın ortasını tahmin et, cevaba göre aralığı yarıya indir.
# ============================================================

print("1 ile 100 arasında bir sayı tutun, ben bulayım.")
alt = 1
ust = 100
deneme = 0

while True:
    tahmin = (alt + ust) // 2          # aralığın ortası
    deneme += 1
    cevap = input(f"Tahminim {tahmin}. (b)üyük, (k)üçük ya da (d)oğru? ")
    if cevap == "d":
        print(f"{deneme} tahminde buldum!")
        break
    elif cevap == "b":                 # tuttuğunuz sayı daha BÜYÜK
        alt = tahmin + 1               # tahmin ve altı elendi
    elif cevap == "k":                 # tuttuğunuz sayı daha KÜÇÜK
        ust = tahmin - 1               # tahmin ve üstü elendi

# Örnek (tutulan 73): 50 b -> 75 k -> 62 b -> 68 b -> 71 b -> 73 d  (6 tahmin)
# Her tahminde aralık yarıya iner: 100 -> 50 -> 25 -> 12 -> 6 -> 3 -> 1. En fazla 7 tahmin.
# Not: Yanlış harf yazılırsa (ör. "x") aynı tahmini tekrar sorar ama deneme sayısı artar.
