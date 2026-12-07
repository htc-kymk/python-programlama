# ============================================================
# for ve kalıplar: ORTA alıştırmalar  (PDF Bölüm 2.1, alıştırma 4-5)
# ============================================================

# --- 4. 3 veya 5 ---
# 1 ile n arasında 3'e VEYA 5'e bölünenlerin toplamı.
n = int(input("n: "))
toplam = 0
for sayi in range(1, n + 1):
    if sayi % 3 == 0 or sayi % 5 == 0:     # toplayıcı + koşul
        toplam = toplam + sayi
print(f"Toplam: {toplam}")
# Test: 10 -> 3 + 5 + 6 + 9 + 10 = 33   (15 iki kez SAYILMAZ, or tek kontrol)
print("*" * 30 + "\n")

# --- 5. Not analizi: üç kalıp birden ---
toplam = 0          # toplayıcı
gecen = 0           # sayaç
en_yuksek = -1      # en büyük (notlar 0-100, -1'den küçük not olmaz)
for i in range(1, 6):
    not_ = int(input(f"{i}. not: "))      # "not" Python'da özel kelime, o yüzden not_
    toplam = toplam + not_
    if not_ >= 50:
        gecen = gecen + 1
    if not_ > en_yuksek:
        en_yuksek = not_
print(f"Ortalama: {toplam / 5}, En yüksek: {en_yuksek}, Geçen: {gecen} kişi")
# Test: 40, 75, 90, 50, 20 -> Ortalama 55.0, En yüksek 90, Geçen 3
# DİKKAT: İki ayrı if (elif değil). İkisi de her notta kontrol edilmeli.
