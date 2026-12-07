# ============================================================
# 2.1 Sınıf alıştırmaları: Kalıplar ve mantık hatası  (PDF Bölüm 2.1, mor kutular)
# ============================================================

# --- Hangi kalıp? (sözlü) ---
# a) Sınıfın not ortalaması     -> toplayıcı (+ sayaç / adet)
# b) Kaç öğrenci geçti?         -> sayaç
# c) En düşük not               -> en büyük kalıbı (işaret < )
# d) 100 alan biri var mı?      -> bayrak
# e) Bir haftalık harcama       -> toplayıcı

# --- İz tablosu: her turda i ve toplam? ---
toplam = 0
for i in range(1, 8, 2):
    toplam = toplam + i
print(toplam)
# Tur | i | toplam
#  1  | 1 |   1
#  2  | 3 |   4
#  3  | 5 |   9
#  4  | 7 |  16      -> ekrana 16 yazar (8 dahil değil)
print("*" * 30)

# --- Mantık hatası: hata mesajı yok ama sonuç yanlış ---
# HATALI:
# carpim = 0
# for i in range(1, 6):
#     carpim = carpim * i
# print(carpim)     # 120 bekliyorduk ama 0 yazar
# Neden? 0 ile başlayan çarpım hep 0 kalır.

# DÜZELTİLMİŞ:
carpim = 1
for i in range(1, 6):
    carpim = carpim * i
print(carpim)       # 120
