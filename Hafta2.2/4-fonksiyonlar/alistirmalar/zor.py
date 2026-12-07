# ============================================================
# Fonksiyonlar: ZOR alıştırmalar  (PDF Bölüm 4.4, alıştırma 7-9)
# ============================================================

# --- 7. Video süresi: dünkü Problem 1, metin döndüren fonksiyon ---
def sure_yaz(toplam):
    saat = toplam // 3600
    kalan = toplam % 3600
    return f"{saat} saat, {kalan // 60} dakika, {kalan % 60} saniye"

for saniye in [59, 60, 3665, 0]:      # föydeki test girdileri, tek seferde
    print(saniye, "->", sure_yaz(saniye))
# Beklenen: 0/0/59, 0/1/0, 1/1/5, 0/0/0
print("*" * 30 + "\n")

# --- 8. Asal mı? return ile bayrağa ve break'e gerek kalmıyor ---
def asal_mi(sayi):
    for bolen in range(2, sayi):
        if sayi % bolen == 0:
            return False          # bölen bulundu: fonksiyon (ve döngü) burada biter
    return True                   # döngü bitti, bölen yok -> asal

for sayi in range(2, 51):
    if asal_mi(sayi):
        print(sayi, end=" ")
print()
# Beklenen: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# Karşılaştırın: 2-for/kaliplar/asal_mi.py (bayrak + break) ile aynı iş, daha kısa.
# DİKKAT: return True döngünün İÇİNE yazılırsa ilk bölende karar verir, yanlış olur.
print("*" * 30 + "\n")

# --- 9. En büyük: max() olmadan, Bölüm 2.1'deki kalıp ---
def en_buyuk(liste):
    en_b = liste[0]               # ilk elemanı en büyük kabul et
    for x in liste:
        if x > en_b:
            en_b = x
    return en_b

print(en_buyuk([12, 45, 7, 45, 30]))   # 45
print(en_buyuk([-5, -2, -9]))          # -2  (0 ile başlasaydık yanlışlıkla 0 çıkardı)
