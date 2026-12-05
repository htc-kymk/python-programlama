# ============================================================
# Karar yapıları: KOLAY alıştırmalar  (PDF Bölüm 7.6, alıştırma 1-3)
# ============================================================

# --- 1. Şifre ---
sifre = input("Bir şifre giriniz: ")      # şifre metindir, int() gerekmez
if sifre == "python":
    print("Giriş başarılı.")
else:
    print("Şifre yanlış.")

# --- 2. Hangisi büyük? ---
# DİKKAT: Sayıları karşılaştıracağımız için int() şart.
# int() olmadan "10" ile "9" metin olarak karşılaştırılır ve "9" büyük çıkar
# (metinler sözlükteki gibi harf harf karşılaştırılır: "1" < "9").
birinci = int(input("Birinci sayıyı giriniz: "))
ikinci = int(input("İkinci sayıyı giriniz: "))

if birinci > ikinci:
    print(f"{birinci}, {ikinci} sayısından büyüktür.")
elif birinci == ikinci:
    print("Sayılar eşittir.")
else:
    print(f"{birinci}, {ikinci} sayısından küçüktür.")

# --- 3. Pozitif mi negatif mi? ---
# int() olmazsa "sayi > 0" satırı TypeError verir: metin ile sayı karşılaştırılamaz.
sayi = int(input("Bir sayı giriniz: "))

if sayi > 0:
    print(f"{sayi} pozitiftir.")
elif sayi < 0:
    print(f"{sayi} negatiftir.")
else:                                     # ne büyük ne küçükse geriye tek ihtimal kalır: 0
    print("Sayı sıfırdır.")
