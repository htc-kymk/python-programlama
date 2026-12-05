# ============================================================
# Problem 6: Otopark ücretlendirme  [Orta]  (PDF Bölüm 9.3)
# İlk saat 50 TL, sonraki saatler 30 TL, günlük en fazla 250 TL. Süre 1-24 saat.
# Test (föy): 1 -> 50, 4 -> 140, 8 -> 260 -> 250, 12 -> 380 -> 250, 0 / 25 / 2,5 -> Hata
# ============================================================

# 1. Girdi
metin = input("Kaç saat kaldınız? (1-24): ")

# 2. Süreyi kontrol et: önce tam sayı mı, sonra aralıkta mı? (iç içe if)
if not metin.isdigit():
    print("Hata: geçersiz süre")
else:
    saat = int(metin)
    if saat < 1 or saat > 24:
        print("Hata: geçersiz süre")
    else:
        # 3. İlk saati ayır, 4. normal ücret
        sonraki_saat = saat - 1               # 1 saatlik müşteri için 0 olur
        normal_ucret = 50 + sonraki_saat * 30

        # 5. Üst sınır: önce hesapla, sonra karar ver
        if normal_ucret > 250:
            odenecek = 250
        else:
            odenecek = normal_ucret

        # 6. Göster
        print(f"Normal ücret: {normal_ucret} TL")
        print(f"Ödenecek tutar: {odenecek} TL")
