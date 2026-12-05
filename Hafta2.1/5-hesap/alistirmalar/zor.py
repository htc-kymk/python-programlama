# ============================================================
# Hesap: ZOR alıştırmalar  (PDF Bölüm 5.3, alıştırma 6-7)
# ============================================================

# --- 6. Banknot makinesi: büyükten küçüğe, her adımda kalan parayla devam ---
kalan_para = 187
yuzluk = kalan_para // 100       # 1
kalan_para = kalan_para % 100    # 87
ellilik = kalan_para // 50       # 1
kalan_para = kalan_para % 50     # 37
yirmilik = kalan_para // 20      # 1
kalan_para = kalan_para % 20     # 17
onluk = kalan_para // 10         # 1
kalan_para = kalan_para % 10     # 7
beslik = kalan_para // 5         # 1
birlik = kalan_para % 5          # 7 % 5 = 2

print(f"100: {yuzluk}, 50: {ellilik}, 20: {yirmilik}, 10: {onluk}, 5: {beslik}, 1: {birlik}")
# Kontrol: 100 + 50 + 20 + 10 + 5 + 2 = 187
print("*" * 30 + "\n")

# --- 7. Basamaklar ---
sayi = 472
yuzler = sayi // 100       # 472 // 100 = 4
onlar = sayi // 10 % 10    # önce 472 // 10 = 47, sonra 47 % 10 = 7
birler = sayi % 10         # 472 % 10 = 2  (son basamak)
print(yuzler, onlar, birler)
print(f"Basamakların toplamı: {yuzler + onlar + birler}")   # 13
