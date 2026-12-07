# ============================================================
# 0. Isınma: önce tahmin edin, sonra çalıştırın  (PDF Bölüm 0, mor kutu)
# ============================================================

# --- 1. DIV ve MOD ---
print(100 // 7, 100 % 7)
print("*" * 30)

# --- 2. Girdi kontrolü ---
metin = "12a"
if not metin.isdigit():
    print("Geçersiz")
else:
    print(int(metin) * 2)
print("*" * 30)

# --- 3. and / or ---
x = 5
print(x > 3 and x < 10, x < 3 or x == 5)
# Cevap: True True
# and: ikisi de doğru olmalı (5 > 3 ve 5 < 10 -> True)
# or: biri doğru yeter (5 < 3 yanlış ama 5 == 5 doğru -> True)
