# ============================================================
# 2.1 Kalıp 3: En büyüğü bulmak  (PDF Bölüm 2.1)
# Soru: "En büyüğü hangisi?"
# Önce: en_buyuk = ilk değer   İçinde: if x > en_buyuk: en_buyuk = x
# ============================================================

en_buyuk = int(input("1. sayı: "))        # ilk sayıyı en büyük kabul et

for i in range(2, 6):                     # 2., 3., 4., 5. sayılar
    sayi = int(input(f"{i}. sayı: "))
    if sayi > en_buyuk:                    # daha büyüğü gelirse
        en_buyuk = sayi                    # kutudakini değiştir

print(f"En büyük sayı: {en_buyuk}")

# Test: 12, 45, 7, 45, 30 -> 45
# Neden en_buyuk = 0 ile başlamadık?
# -> -5, -2, -9, -7, -3 girilirse sonuç yanlışlıkla 0 çıkardı. İlk değer her durumda doğru.
# En küçük için: işareti < yapmak yeterli.
