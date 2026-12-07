# ============================================================
# 2. for ve range: Belirli sayıda tekrar  (PDF Bölüm 2)
# Kaç kez tekrar edeceğimizi BİLİYORSAK for daha pratik.
# i bir kutu: her turda içine sıradaki sayı konur. Sayacı for kendisi artırır.
# ============================================================

for i in range(1, 6):
    print(f"{i}. tur")
# 1. tur ... 5. tur  (6 dahil DEĞİL)
print("*" * 30 + "\n")

# --- range yazımları (tahtaya tablo olarak) ---
print(list(range(5)))           # [0, 1, 2, 3, 4]       0'dan başlar, 5 dahil değil
print(list(range(1, 6)))        # [1, 2, 3, 4, 5]       başlangıç dahil, bitiş değil
print(list(range(0, 11, 2)))    # [0, 2, 4, 6, 8, 10]   üçüncü sayı = adım
print(list(range(10, 0, -1)))   # [10, 9, ..., 1]       geri sayım: adım eksi
# NOT: list(...) sadece hepsini bir arada görmek için. Derste for içinde kullanıyoruz.
# DİKKAT: range(1, 10) içinde 10 YOK. 1-10 için range(1, 11).
print("*" * 30 + "\n")

# --- Sınıf alıştırması: Her range hangi sayıları üretir? (önce tahmin) ---
print("a)", list(range(3)))          # 0 1 2
print("b)", list(range(2, 5)))       # 2 3 4
print("c)", list(range(0, 10, 3)))   # 0 3 6 9
print("d)", list(range(5, 0, -1)))   # 5 4 3 2 1
print("e)", list(range(4, 4)))       # boş! başlangıç = bitiş -> hiç sayı yok
# Soru: 1-20 arası çift sayılar? -> range(2, 21, 2)
print("çiftler:", list(range(2, 21, 2)))
