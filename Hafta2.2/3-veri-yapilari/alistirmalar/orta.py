# ============================================================
# Veri yapıları: ORTA alıştırmalar  (PDF Bölüm 3.6, alıştırma 4-6)
# ============================================================

# --- 4. Uzun isimler ---
isimler = ["Ali", "Ayşe", "Mehmet", "Zeynep", "Can"]
for isim in isimler:
    if len(isim) > 4:                  # len metinde harf sayısını verir
        print(isim)
# Beklenen: Mehmet, Zeynep  (Ayşe 4 harf, "4'ten uzun" değil)
print("*" * 30 + "\n")

# --- 5. Farklı sayılar ---
sayilar = [3, 7, 3, 9, 7, 1]
farkli = set(sayilar)                  # küme tekrarları atar
print(f"{len(farkli)} farklı sayı var: {sorted(farkli)}")
# Beklenen: 4 farklı sayı var: [1, 3, 7, 9]
print("*" * 30 + "\n")

# --- 6. Kafe hesabı ---
fiyatlar = {"çay": 15, "simit": 20, "su": 10}
toplam = 0                             # toplayıcı
while True:
    urun = input("Ürün (bitirmek için q): ")
    if urun == "q":
        break
    if urun in fiyatlar:
        toplam = toplam + fiyatlar[urun]   # fiyatı sözlükten anahtarla al
    else:
        print("Menüde yok")
print(f"Toplam hesap: {toplam} TL")
# Test: çay, simit, kahve (menüde yok), çay, q -> 50 TL
