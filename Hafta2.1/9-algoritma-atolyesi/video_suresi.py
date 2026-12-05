# ============================================================
# Problem 1: Video süresini hesaplama  [Kolay]  (PDF Bölüm 9.1)
# Girdi: toplam saniye     Çıktı: saat, dakika, saniye
# Yöntem: föydeki 5 adımı yorum satırı yaptık, altlarına kodu yazdık.
# Test (föy): 59 -> 0/0/59, 60 -> 0/1/0, 3665 -> 1/1/5, 0 -> 0/0/0, -1 ve 2,5 -> Hata
# ============================================================

# 1. Girdi: toplam saniyeyi al
sn_metin = input("Toplam saniyeyi giriniz: ")

# 2. Geçerli mi? (negatif olmayan tam sayı)
if not sn_metin.isdigit():
    print("Hata: geçersiz süre")
else:
    toplam = int(sn_metin)

    # 3. Saatleri ayır
    saat = toplam // 3600          # DIV: kaç tam saat?
    kalan_sn = toplam % 3600       # MOD: saatler ayrıldıktan sonra kalan saniye

    # 4. Dakika ve saniyeyi ayır
    dakika = kalan_sn // 60        # DİKKAT: toplam'dan değil, kalan_sn'den!
    saniye = kalan_sn % 60         # toplam // 60 yazsaydık 3665 için 61 dakika çıkardı

    # 5. Sonucu göster
    print(f"{saat} saat, {dakika} dakika, {saniye} saniye")
