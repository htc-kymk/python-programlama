# ============================================================
# 9.2 Ürünleri kutulara yerleştirme: İSKELET  (PDF Bölüm 9.2)
# Öğrencinin PDF'te gördüğü boşluklu hal. Ekrana bunu açıp birlikte doldurun.
# Dolu hali: kutular.py
# Bu dosya boşluklar doldurulmadan ÇALIŞMAZ (SyntaxError), o yüzden kod yorum satırında.
# ============================================================

# # 1. Girdi: ürün sayısını al
# metin = input("Ürün sayısı: ")
#
# # 2. Geçerli mi? Değilse hata göster
# if ______________________:              # cevap: not metin.isdigit()
#     print("Hata: geçersiz ürün sayısı")
# else:
#     urun = int(metin)
#
#     # 3. Tam dolu kutular (DIV)
#     dolu = ______________               # cevap: urun // 12
#
#     # 4. Artan ürünler (MOD)
#     artan = ______________              # cevap: urun % 12
#
#     # 5. Ek kutu gerekli mi?
#     if ______________:                  # cevap: artan > 0
#         toplam_kutu = ______________    # cevap: dolu + 1
#     else:
#         toplam_kutu = dolu
#
#     # 6. Üç sonucu göster
#     print(f"Tam dolu kutu: {dolu}")
#     print(f"Artan ürün: {artan}")
#     print(f"Toplam kutu: {toplam_kutu}")

# Sınıf alıştırması 3: 5. adımdaki if olmasaydı (hep dolu + 1) hangi test yanlış çıkar?
# -> 24 (2 kutu yerine 3) ve 0 (0 yerine 1): artan 0 olan testler.
