# ============================================================
# 7.4 elif örneği: sinema bileti  (PDF Bölüm 7.4)
# 12 yaş altı 50 TL, 65 ve üstü 60 TL, diğerleri 100 TL.
# ============================================================

yas = int(input("Yaşınız: "))

if yas < 12:
    fiyat = 50
elif yas >= 65:
    fiyat = 60
else:
    fiyat = 100

print(f"Bilet fiyatınız: {fiyat} TL")

# Deneyin: 8 -> 50 TL, 70 -> 60 TL, 30 -> 100 TL. Sınır değerleri de deneyin: 12 ve 65.
