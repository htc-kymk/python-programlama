# ============================================================
# 1.3 Birden fazla şart: while True + break  (PDF Bölüm 1.3)
# Şart: tam sayı VE 1 ile 24 arasında. Dünkü ödev: Problem 6 (otopark) girdi kısmı.
# ============================================================

while True:
    metin = input("Kaç saat kaldınız? (1-24): ")
    if metin.isdigit():
        saat = int(metin)
        if saat >= 1 and saat <= 24:
            break                    # geçerli: döngüden çık
    print("Geçersiz süre, tekrar deneyin.")   # break olmadıysa buraya gelinir

print(f"{saat} saat girdiniz.")

# Test: 30 -> tekrar, abc -> tekrar, 0 -> tekrar, 8 -> 8 saat girdiniz.
# print neden if'lerin dışında? Geçerliyse break ile zaten çıktık;
# geçersiz olan HER durumda (harf, 0, 30) bu satıra düşülür.
