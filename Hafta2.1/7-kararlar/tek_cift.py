# ============================================================
# 7.3 else: değilse bunu yap  (PDF Bölüm 7.3)
# Akış şemasındaki karar kutusunun iki yolu var.
#   if bloğu   -> Evet yolu
#   else bloğu -> Hayır yolu
# == "eşit mi?" diye okunur. Tek = değer atar, çift == karşılaştırır.
# ============================================================

sayi = int(input("Bir sayı girin: "))

if sayi % 2 == 0:                       # 2'ye bölümünden kalan 0 mı?
    print(f"{sayi} çift bir sayıdır.")
else:
    print(f"{sayi} tek bir sayıdır.")
