# ============================================================
# for ve kalıplar: ZOR alıştırmalar  (PDF Bölüm 2.1, alıştırma 6-8)
# ============================================================

# --- 6. Rakamlar toplamı ---
# Son rakam: sayi % 10, kalan kısım: sayi // 10. Kaç rakam olduğu belli değil -> while
sayi = int(input("Sayı: "))
rakam_toplami = 0
while sayi > 0:
    rakam_toplami = rakam_toplami + sayi % 10   # son rakamı ekle
    sayi = sayi // 10                           # son rakamı at
print(f"Rakamlar toplamı: {rakam_toplami}")
# Test: 2026 -> 2 + 0 + 2 + 6 = 10
# İz: 2026 -> +6, 202 -> +2, 20 -> +0, 2 -> +2, 0 -> dur
print("*" * 30 + "\n")

# --- 7. Fizz Buzz ---
for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:     # DİKKAT: bu koşul EN ÜSTTE olmalı
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
# Sınıfa sorun: "ikisine de bölünüyor" koşulu en alta konursa? -> 15'te "Fizz" yazar,
# çünkü elif zinciri ilk doğru koşulda durur.
print("*" * 30 + "\n")

# --- 8. 2-50 arası asallar ---
# asal_mi.py'yi başka bir for'un içine koyuyoruz (iç içe döngü).
for sayi in range(2, 51):
    asal = True                        # DİKKAT: bayrak her sayı için yeniden kalkmalı
    for bolen in range(2, sayi):
        if sayi % bolen == 0:
            asal = False
            break                      # yalnızca İÇTEKİ döngüden çıkar
    if asal:
        print(sayi, end=" ")
print()
# Beklenen: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
