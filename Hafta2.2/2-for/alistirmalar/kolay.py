# ============================================================
# for ve kalıplar: KOLAY alıştırmalar  (PDF Bölüm 2.1, alıştırma 1-3)
# ============================================================

# --- 1. Geri sayım (for) ---
for i in range(10, 0, -1):     # 10'dan başla, 0'a gelmeden dur, adım -1
    print(i)
print("Başla!")
# Karşılaştırın: while ile 4 satır, for ile 2 satır. Sayacı for kendisi yönetiyor.
print("*" * 30 + "\n")

# --- 2. 1'den n'e toplam ---
n = int(input("n: "))
toplam = 0                     # toplayıcı
for i in range(1, n + 1):      # n dahil olsun diye n + 1
    toplam = toplam + i
print(f"Toplam: {toplam}")
# Test: 10 -> 55, 100 -> 5050
print("*" * 30 + "\n")

# --- 3. Çiftler (1-50) ---
for sayi in range(2, 51, 2):
    print(sayi, end=" ")       # end=" " -> alt satıra geçmez, boşluk bırakır
print()                        # en sonda bir kez alt satıra geç
# Başka çözüm: for sayi in range(1, 51): if sayi % 2 == 0: ...
