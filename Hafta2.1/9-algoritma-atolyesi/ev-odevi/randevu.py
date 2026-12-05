# ============================================================
# Problem 5: Randevu saatleri çakışıyor mu?  [Orta]  (PDF Bölüm 9.4, ev ödevi)
# Mantık: Çakışmamanın iki yolu var -> yeni randevu ÖNCE biter VEYA SONRA başlar.
# Bir randevunun bittiği saatte diğeri başlayabilir (eşitlik uygundur).
# Test (föy, mevcut 10-12): 9-10 uygun, 11-13 çakışır, 10-12 çakışır,
#                           12-14 uygun, 9-13 çakışır, 14-12 ve 25-26 Hata
# ============================================================

# 1. Girdi: dört saat
mevcut_bas_metin = input("Mevcut randevu başlangıç saati: ")
mevcut_bit_metin = input("Mevcut randevu bitiş saati: ")
yeni_bas_metin = input("Yeni randevu başlangıç saati: ")
yeni_bit_metin = input("Yeni randevu bitiş saati: ")

# Dört girdinin dördü de tam sayı olmalı (parantez içi and, başında not)
if not (mevcut_bas_metin.isdigit() and mevcut_bit_metin.isdigit()
        and yeni_bas_metin.isdigit() and yeni_bit_metin.isdigit()):
    print("Hata: geçersiz saat")
else:
    mevcut_bas = int(mevcut_bas_metin)
    mevcut_bit = int(mevcut_bit_metin)
    yeni_bas = int(yeni_bas_metin)
    yeni_bit = int(yeni_bit_metin)

    # 2. Saatleri doğrula, 3.-5. sırayla karar ver
    # Uzun koşul parantez içinde olduğu için alt satıra bölünebilir.
    if (mevcut_bas > 23 or yeni_bas > 23 or mevcut_bit > 24 or yeni_bit > 24
            or mevcut_bas >= mevcut_bit or yeni_bas >= yeni_bit):
        print("Hata: geçersiz saat")
    elif yeni_bit <= mevcut_bas:         # <= : eşitlik uygun (10'da biter, 10'da başlar)
        print("Uygun: yeni randevu, mevcut randevu başlamadan bitiyor")
    elif yeni_bas >= mevcut_bit:         # >= : 12'de biter, 12'de başlar -> uygun
        print("Uygun: yeni randevu, mevcut randevu bittikten sonra başlıyor")
    else:
        print("Çakışıyor")
