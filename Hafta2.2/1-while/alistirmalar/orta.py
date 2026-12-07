# ============================================================
# while: ORTA alıştırmalar  (PDF Bölüm 1.3, alıştırma 3-4)
# ============================================================

# --- 3. Kumbara ---
# Sürekli para iste ve topla; 0 girilince toplam birikimi yaz.
birikim = 0                # toplayıcı: döngüden ÖNCE sıfırla
while True:
    para = int(input("Para (bitirmek için 0): "))
    if para == 0:
        break
    birikim = birikim + para
print(f"Toplam birikim: {birikim} TL")
# Test: 50, 20, 30, 0 -> 100 TL
print("*" * 30 + "\n")

# --- 4. Ödevi geliştir: kutular.py (döngülü) ---
metin = input("Ürün sayısı: ")
while not metin.isdigit():
    print("Geçersiz ürün sayısı, tekrar deneyin.")
    metin = input("Ürün sayısı: ")

urun = int(metin)
dolu = urun // 12
artan = urun % 12
if artan > 0:
    toplam_kutu = dolu + 1      # artan ürün varsa bir kutu daha gerekir
else:
    toplam_kutu = dolu
print(f"Tam dolu kutu: {dolu}, artan ürün: {artan}, toplam kutu: {toplam_kutu}")
# Test: abc -> tekrar, 30 -> 2 dolu, 6 artan, 3 kutu
# NOT: Herkes ödevden farklı bir program seçebilir; kalıp hep aynı: if -> while.
