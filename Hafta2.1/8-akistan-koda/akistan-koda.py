# ============================================================
# 8.4 Sınıf alıştırması: Akıştan koda  (PDF Bölüm 8.4, mor kutu)
# ============================================================

# --- 1. isdigit() ne verir? ---
print("100".isdigit())     # True
print("-5".isdigit())      # False  (- rakam değil)
print("3.0".isdigit())     # False  (. rakam değil)
print("007".isdigit())     # True   (int("007") -> 7)
print(" 5".isdigit())      # False  (boşluk rakam değil!)

# --- 2. Kütüphane: üye değil VE geciken kitabı var -> ne yazar? ---
# "Ret: önce üye olmalısınız." -> elif zinciri ilk doğru koşulda durur, tek ret nedeni yazar.

# --- 3. elif sırasını değiştirirsek? ---
# Evet değişir. Örnek: üye değil + geciken var. gecikme kontrolü üste alınırsa
# "geciken kitabı iade edin" yazar; ilk ret nedeni değişmiş olur.

# --- 4. Eşleştirme (föy -> Python) ---
# a) "Ürün sayısını al"            -> metin = input(...)
# b) "Artan ürün 0'dan büyük mü?"  -> if artan > 0:
# c) "Toplam kutu = dolu kutu + 1" -> toplam_kutu = dolu + 1
# d) "Sonucu göster"               -> print(...)

# --- 8.5 Algoritmayı koda çevirme tarifi ---
# 1. Girdi ve çıktı: kaç input, kaç print?
# 2. Föydeki adımları # ile yorum satırı yap (iskelet)
# 3. Her yorumun altına kodu yaz
# 4. Föydeki test tablosunun HER satırını dene
