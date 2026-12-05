# ============================================================
# 8.2 Girdi kontrolü: "Tam sayı mı, negatif değil mi?"  (PDF Bölüm 8.2)
# Metni sayıya çevirmeden ÖNCE kontrol ederiz, yoksa
# int("on") gibi bir girdi programı ValueError ile durdurur.
# .isdigit() = "hepsi rakam mı?"
#   "25", "0"       -> True
#   "-1"            -> False (- rakam değil)
#   "2,5" ve "2.5"  -> False (virgül/nokta rakam değil)
#   "on", ""        -> False
# Yani tek hamlede föydeki iki şartı kontrol eder: tam sayı mı, negatif değil mi.
#
# Diğer kontroller (tahtaya):
#   1 ile 24 arası      -> önce isdigit(), sonra if saat < 1 or saat > 24: hata
#   evet ya da hayır    -> if cevap != "evet" and cevap != "hayır": hata
#   pozitif ondalıklı   -> agirlik = float(input(...)), sonra if agirlik <= 0: hata
# ============================================================

metin = input("Ürün sayısı: ")

if metin.isdigit():
    urun = int(metin)          # artık güvenle sayıya çevirebiliriz
    print(f"{urun} ürün girdiniz.")
else:
    print("Hata: geçersiz ürün sayısı")

# Test: 12 -> 12 ürün, -3 -> hata, 2,5 -> hata, on -> hata
