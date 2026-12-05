# ============================================================
# Problem 3: Ürünleri kutulara yerleştirme  [Kolay]  (PDF Bölüm 9.2)
# Bir kutuya en fazla 12 ürün sığar.
# Test (föy): 24 -> 2/0/2   25 -> 2/1/3   7 -> 0/7/1   0 -> 0/0/0   -3 ve 2,5 -> Hata
# ============================================================

# 1. Girdi
urun_metin = input("Ürün sayısını giriniz: ")

# 2. Geçerli mi?
if not urun_metin.isdigit():
    print("Hata: geçersiz ürün sayısı")
else:
    urun = int(urun_metin)

    # 3. ve 4. Tam dolu kutular (DIV) ve artan ürünler (MOD)
    dolu_kutu = urun // 12
    artan = urun % 12

    # 5. Ek kutu gerekli mi? Yalnızca artan ürün varsa yeni kutu açılır.
    if artan > 0:
        toplam_kutu = dolu_kutu + 1
    else:
        toplam_kutu = dolu_kutu
    # Bu if olmasa ve hep +1 yazsaydık hangi testler yanlış çıkardı? (24 ve 0)

    # 6. Sonuçlar
    print(f"Tam dolu kutu: {dolu_kutu}")
    print(f"Artan ürün: {artan}")
    print(f"Toplam kutu: {toplam_kutu}")
