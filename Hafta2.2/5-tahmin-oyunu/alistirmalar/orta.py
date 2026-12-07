# ============================================================
# Tahmin oyunu: ORTA alıştırmalar  (PDF Bölüm 5.3, alıştırma 2-4)
# 2 ve 3 aynı programda: tahmin_oyunu.py'nin geliştirilmiş hali
# ============================================================

import random

# --- 2. Hak sınırı + 3. Geçersiz tahmin ---
gizli_sayi = random.randint(1, 20)
hak = 5
deneme = 0
bildi = False                          # bayrak: bildi mi?

while deneme < hak:
    tahmin = int(input("Tahminin (1-20): "))
    if tahmin < 1 or tahmin > 20:
        print("Geçersiz sayı!")
        continue                       # turun geri kalanını atla: deneme ARTMAZ
    deneme += 1

    if tahmin == gizli_sayi:
        bildi = True
        break
    elif tahmin < gizli_sayi:
        print("Daha BÜYÜK.")
    else:
        print("Daha KÜÇÜK.")

if bildi:
    print(f"Tebrikler! {deneme} denemede buldun.")
else:
    print(f"Hakkın bitti! Sayı {gizli_sayi} idi.")
# YENİ: continue -> döngünün o turunu bırakıp bir sonraki tura geçer.
# break ile continue farkı? break döngüyü bitirir, continue sadece o turu.
print("*" * 30 + "\n")

# --- 4. Çift zar ---
# Kaç atış gerektiği belli değil -> while
atis = 0
while True:
    zar1 = random.randint(1, 6)
    zar2 = random.randint(1, 6)
    atis += 1
    print(f"{atis}. atış: {zar1} ve {zar2}")
    if zar1 == zar2:
        break
print(f"{atis} atışta çift geldi!")
