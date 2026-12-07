# ============================================================
# 2. Örnek: Çarpım tablosu  (PDF Bölüm 2)
# 10 satır yazılacağını BİLİYORUZ -> for
# ============================================================

sayi = int(input("Hangi sayının çarpım tablosu? "))

for i in range(1, 11):              # 1'den 10'a (11 dahil değil)
    print(f"{sayi} x {i} = {sayi * i}")

# Test: 7 -> 7 x 1 = 7 ... 7 x 10 = 70
# range(1, 10) yazsaydık? -> 7 x 10 satırı eksik kalırdı.
