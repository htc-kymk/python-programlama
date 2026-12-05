# ============================================================
# 6.3 Önce tahmin edin  (PDF Bölüm 6.3, mor kutu)
# ============================================================

# --- 1. Kullanıcı 7 yazarsa ne yazar? ---
sayi = input("Bir sayı: ")
print(sayi * 2)
# Cevap: 77  (input metin verir, metin * 2 = iki kez yazılır)

# --- 2. int(input("Yaş: ")) satırına "yedi" yazılırsa? ---
# -> ValueError: invalid literal for int() with base 10: 'yedi'

# --- 3. Hangilerinde int(...) kullanmalıyız? ---
# İsim: hayır | Yaş: evet | Şehir: hayır | Maaş: evet | Telefon: hayır (hesap yapmayız)
