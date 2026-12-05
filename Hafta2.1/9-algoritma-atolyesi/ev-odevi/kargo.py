# ============================================================
# Problem 8: Kargo paketinin ücreti  [Orta]  (PDF Bölüm 9.4, ev ödevi)
# Gerçek ağırlık ile hacimsel ağırlıktan BÜYÜK olanı kullanılır.
# 2 kg ve altı 80 TL, 2-5 kg (2 hariç) 120 TL, 5 kg üstü 180 TL. Yuvarlama yok.
# Test (föy): 1kg 20x20x25 -> 2 kg 80 TL   4kg 20x20x25 -> 4 kg 120 TL
#             2kg 50x30x20 -> 6 kg 180 TL  seçilen 5 -> 120  seçilen 2.01 -> 120
# ============================================================

# 1. Girdi: ondalıklı olabilir -> float(). Nokta ile yazılır: 2.5 (2,5 hata verir)
agirlik = float(input("Gerçek ağırlık (kg): "))
en = float(input("En (cm): "))
boy = float(input("Boy (cm): "))
yukseklik = float(input("Yükseklik (cm): "))
# NOT: Ondalıklı sayılarda isdigit() kullanamayız ("2.5".isdigit() False verir).
# Bu yüzden yalnızca pozitif mi diye bakıyoruz.

# 2. Girdi kontrolü
if agirlik <= 0 or en <= 0 or boy <= 0 or yukseklik <= 0:
    print("Hata: geçersiz değer")
else:
    # 3. Hacimsel ağırlık
    hacimsel = en * boy * yukseklik / 5000

    # 4. Büyük olanı seç
    if agirlik >= hacimsel:
        secilen = agirlik
    else:
        secilen = hacimsel

    # 5. Ücret dilimi: elif zinciri sayesinde "2 ile 5 arası" için ayrıca > 2 yazmaya gerek yok
    if secilen <= 2:
        ucret = 80
    elif secilen <= 5:
        ucret = 120
    else:
        ucret = 180

    # 6. Göster (yuvarlama yok)
    print(f"Hacimsel ağırlık: {hacimsel} kg")
    print(f"Ücretlendirilen ağırlık: {secilen} kg")
    print(f"Ücret: {ucret} TL")
