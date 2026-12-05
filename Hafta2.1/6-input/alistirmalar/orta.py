# ============================================================
# input: ORTA alıştırmalar  (PDF Bölüm 6.3, alıştırma 5-7)
# ============================================================

# --- 5. Not ortalaması ---
sinav1 = int(input("1. sınav notunu giriniz: "))
sinav2 = int(input("2. sınav notunu giriniz: "))
sinav3 = int(input("3. sınav notunu giriniz: "))
ortalama = (sinav1 + sinav2 + sinav3) / 3    # 3 not var, 3'e bölüyoruz
print(f"Ortalama: {ortalama}")
# DİKKAT: Parantez olmasa yalnızca sinav3 / 3 yapılırdı (işlem önceliği).
print("*" * 30 + "\n")

# --- 6. Market fişi ---
fiyat1 = float(input("1. ürünün fiyatını giriniz: "))
fiyat2 = float(input("2. ürünün fiyatını giriniz: "))
fiyat3 = float(input("3. ürünün fiyatını giriniz: "))
toplam = fiyat1 + fiyat2 + fiyat3
kdv_dahil = toplam + toplam * 20 / 100       # ya da kısaca: toplam * 1.20
print(f"Toplam tutar: {toplam} TL, KDV dahil: {kdv_dahil} TL")
print("*" * 30 + "\n")

# --- 7. Tanışma kartı: cevaplar yıldız çizgisiyle çerçevelenir ---
isim = input("Adınız: ")
sehir = input("Şehriniz: ")
hobi = input("Hobiniz: ")
print("*" * 30)
print(f"Ad    : {isim}")
print(f"Şehir : {sehir}")
print(f"Hobi  : {hobi}")
print("*" * 30)
