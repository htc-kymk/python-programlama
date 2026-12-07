# ============================================================
# while: ZOR alıştırmalar  (PDF Bölüm 1.3, alıştırma 5-6)
# ============================================================

# --- 5. Üç hak ---
# En fazla 3 deneme. Doğruysa "Giriş başarılı!", her yanlışta kalan hak,
# 3 yanlıştan sonra "Hesap kilitlendi."
hak = 3
while hak > 0:
    sifre = input("Şifre: ")
    if sifre == "python123":
        print("Giriş başarılı!")
        break                  # doğruysa hak azalmadan çık
    hak = hak - 1
    print(f"Yanlış şifre. Kalan hak: {hak}")

if hak == 0:                   # döngü break ile değil, hak bitince bittiyse
    print("Hesap kilitlendi.")
# Test: a, b, c -> kilitlendi   |   a, python123 -> başarılı (hak = 2, kilit mesajı yok)
print("*" * 30 + "\n")

# --- 6. Ortalama makinesi ---
# q yazılana kadar sayı al; kaç sayı, toplam ve ortalama. Hiç sayı yoksa sıfıra bölme olmasın.
adet = 0                       # sayaç
toplam = 0                     # toplayıcı
while True:
    giris = input("Sayı (bitirmek için q): ")
    if giris == "q":
        break
    toplam = toplam + int(giris)
    adet = adet + 1

if adet > 0:                   # DİKKAT: adet 0 ise toplam / adet -> ZeroDivisionError
    print(f"{adet} sayı girildi. Toplam: {toplam}, ortalama: {toplam / adet}")
else:
    print("Hiç sayı girilmedi.")
# Test: 10, 20, 30, q -> 3 sayı, 60, 20.0   |   hemen q -> Hiç sayı girilmedi.
