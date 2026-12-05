# ============================================================
# Karar yapıları: ZOR alıştırmalar  (PDF Bölüm 7.6, alıştırma 7-9)
# ============================================================

# --- 7. İşlem seçmeli hesap makinesi ---
birinci = float(input("Birinci sayıyı giriniz: "))
ikinci = float(input("İkinci sayıyı giriniz: "))
islem = input("İşlem seçiniz (+ - * /): ")

if islem == "+":
    print(f"Sonuç: {birinci + ikinci}")
elif islem == "-":
    print(f"Sonuç: {birinci - ikinci}")
elif islem == "*":
    print(f"Sonuç: {birinci * ikinci}")
elif islem == "/":
    if ikinci == 0:                       # iç içe if: sıfıra bölmeyi önle
        print("Hata: sıfıra bölünemez.")
    else:
        print(f"Sonuç: {birinci / ikinci}")
else:
    print("Geçersiz işlem.")
# NOT: Sıfır kontrolü olmasa 5 / 0 programı ZeroDivisionError ile durdurur.

# --- 8. Artık yıl ---
# 4'e bölünüyor VE 100'e bölünmüyorsa, YA DA 400'e bölünüyorsa artık yıldır.
yil = int(input("Yılı giriniz: "))

if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print(f"{yil} artık yıldır.")
else:
    print(f"{yil} artık yıl değildir.")
# Test edin: 2024 ve 2000 artık yıl; 1900 ve 2026 değil.
# % ... == 0 -> "tam bölünüyor mu?"   % ... != 0 -> "tam bölünmüyor mu?"

# --- 9. Üç sayının en büyüğü ---
a = int(input("1. sayı: "))
b = int(input("2. sayı: "))
c = int(input("3. sayı: "))

if a >= b and a >= c:          # a, ikisinden de büyük veya eşitse
    en_buyuk = a
elif b >= a and b >= c:
    en_buyuk = b
else:                          # ikisi de değilse en büyük c'dir
    en_buyuk = c

print(f"En büyük: {en_buyuk}")
# Neden >= ? Eşit sayılar girilirse (9, 9, 2) de doğru sonuç çıksın diye.
