# ============================================================
# Problem 4: Ders başarı değerlendirmesi  [Orta]  (PDF Bölüm 9.4, ev ödevi)
# Vize %40, final %60. Geçmek için: ortalama en az 60 VE final en az 50.
# Test (föy): 45,70 -> 60 geçti   90,45 -> 63 kaldı   60,60 -> 60 geçti
#             30,60 -> 48 kaldı   101 ve -1 -> Hata
# ============================================================

# 1. Girdi
vize_metin = input("Vize notu: ")
final_metin = input("Final notu: ")

# 2. Girdi kontrolü: 0-100 arası tam sayı
# isdigit() negatifleri zaten eler, 100'den büyükleri ayrıca kontrol ediyoruz.
if not vize_metin.isdigit() or not final_metin.isdigit():
    print("Hata: not aralık dışında")
else:
    vize = int(vize_metin)
    final = int(final_metin)

    if vize > 100 or final > 100:
        print("Hata: not aralık dışında")
    else:
        # 3.-5. Katkılar ve ortalama (yüzde = yüz üzerinden pay)
        vize_katki = vize * 40 / 100
        final_katki = final * 60 / 100
        ortalama = vize_katki + final_katki
        print(f"Ortalama: {ortalama}")

        # 6. Karar: iki şart da doğru olmalı (VE -> and)
        if ortalama >= 60 and final >= 50:     # "en az" -> >= (sınır dahil)
            print("Sonuç: Geçti")
        else:
            print("Sonuç: Kaldı")
        # 90 / 45 örneği: ortalama 63 ama final 45 -> and'in bir yanı yanlış -> Kaldı
