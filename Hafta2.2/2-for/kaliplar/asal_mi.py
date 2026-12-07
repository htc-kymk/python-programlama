# ============================================================
# 2.1 Kalıp 4: Bayrak (var mı, yok mu?)  (PDF Bölüm 2.1)
# Asal: 1'den ve kendisinden başka sayıya tam bölünmeyen sayı.
# Önce "asal" kabul et (bayrak kalkık), bölen bulursan bayrağı indir.
# ============================================================

sayi = int(input("Bir sayı (2 veya büyük): "))
asal = True                          # bayrak: şimdilik asal kabul et

for bolen in range(2, sayi):         # 2'den sayi-1'e kadar dene
    if sayi % bolen == 0:            # tam bölen bulundu
        asal = False                 # bayrağı indir
        break                        # aramaya devam etmeye gerek yok

if asal:                             # if asal == True ile aynı
    print(f"{sayi} asal bir sayıdır.")
else:
    print(f"{sayi} asal değildir, {bolen} sayısına bölünür.")

# Test: 91 -> 7'ye bölünür, 97 -> asal, 2 -> asal (döngü hiç dönmez), 9 -> 3'e bölünür
# NOT: break sayesinde bolen, bulunan İLK bölende kalır; o yüzden else'te kullanabiliyoruz.
