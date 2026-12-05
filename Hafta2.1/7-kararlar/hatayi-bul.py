# ============================================================
# 7.5 Sınıf alıştırması: Hatayı bul  (PDF Bölüm 7.5)
# Hatalı halleri yorum satırında; açıp çalıştırarak gösterebilirsiniz.
# ============================================================

# --- 1 ---  SyntaxError: expected ':'
# yas = 20
# if yas > 18
#     print("Yetişkin")
yas = 20
if yas > 18:                  # koşulun sonunda : olmalı
    print("Yetişkin")

# --- 2 ---  SyntaxError: tek = değer atar, karşılaştırmaz
# sayi = 5
# if sayi = 5:
#     print("Beş")
sayi = 5
if sayi == 5:                 # karşılaştırma için ==
    print("Beş")
