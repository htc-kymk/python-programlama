# ============================================================
# 3.3 Önce tahmin edin, sonra çalıştırın  (PDF Bölüm 3.3, mor kutular)
# İpucu: kutuları kâğıda çizin, her satırda içindekini güncelleyin.
# ============================================================

x = 10
x = x + 5            # 15
x = x * 2            # 30
print(x)             # 30
print("*" * 30)

a = 3
b = a                # b'ye a'nın O ANKİ değeri (3) kopyalanır
a = 7                # a değişti ama b etkilenmez
print(b)             # 3

# --- Hangileri geçerli değişken adı? (sözlü) ---
# yas2        geçerli
# 2yas        GEÇERSİZ: rakamla başlayamaz
# ad soyad    GEÇERSİZ: boşluk olamaz (ad_soyad yazılır)
# ad_soyad    geçerli
# toplam-puan GEÇERSİZ: - işareti çıkarma sanılır
# toplamPuan  geçerli (ama Python'da genelde toplam_puan yazılır)
# Not: isim ve Isim iki AYRI kutudur, Python büyük/küçük harfe dikkat eder.
