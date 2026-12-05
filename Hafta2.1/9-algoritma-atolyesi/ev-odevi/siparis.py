# ============================================================
# Problem 10: İnternet mağazasında sipariş  [Zor]  (PDF Bölüm 9.4, ev ödevi)
# Fiyat 120 TL, stok 5, bakiye 500 TL. Kullanıcı adet girer.
# Kural: ÖNCE bütün kontroller, EN SON stok ve bakiye birlikte güncellenir.
# Başarısız bir işlem hiçbir kaydı değiştirmez.
# Test (föy): 0 -> geçersiz   3 -> 360 TL, stok 2, bakiye 140   5 -> bakiye yetersiz
#             6 -> stok yetersiz   -1 ve 2,5 -> geçersiz   (her başarısızda stok 5, bakiye 500)
# ============================================================

# Sistemde zaten bilinen değerler
fiyat = 120
stok = 5
bakiye = 500

# 1. Girdi
adet_metin = input("Kaç adet almak istiyorsunuz? ")

# 2.-5. Önce bütün kontroller
if not adet_metin.isdigit():
    print("Geçersiz adet")
else:
    adet = int(adet_metin)
    toplam = adet * fiyat          # hesapla ama henüz hiçbir şeyi değiştirme

    if adet == 0:
        print("Geçersiz adet")
    elif adet > stok:
        print("Stok yetersiz")
    elif toplam > bakiye:
        print(f"Bakiye yetersiz (tutar: {toplam} TL)")
    else:
        # 6. Hepsi tamamsa stok ve bakiye birlikte güncellenir
        stok = stok - adet
        bakiye = bakiye - toplam
        print(f"Sipariş başarılı. Tutar: {toplam} TL")

# Kalanlar her durumda gösterilir (föy: "kalanları göster"), bu yüzden en solda.
print(f"Kalan stok: {stok}, kalan bakiye: {bakiye} TL")

