# ============================================================
# 7.5 Sınıf alıştırması: Mantık hatası  (PDF Bölüm 7.5)
# Hata mesajı yok ama 90 alan öğrenciye yanlış harf notu veriyor.
# ============================================================

# HATALI:
not_ = 90

if not_ >= 50:
    print("CC")          # 90 >= 50 doğru -> burada durur, CC yazar!
elif not_ >= 85:
    print("AA")          # hiç bakılmaz

# Neden? Python koşulları yukarıdan aşağıya kontrol eder ve İLK doğru olanda durur.

# DÜZELTİLMİŞ: büyük eşik önce
if not_ >= 85:
    print("AA")
elif not_ >= 50:
    print("CC")
