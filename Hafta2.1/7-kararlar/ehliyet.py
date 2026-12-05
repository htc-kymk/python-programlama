# ============================================================
# 7.2 if: koşul doğruysa çalıştır  (PDF Bölüm 7.2)
# Anlatırken iki kural:
#   1. Koşulun sonuna iki nokta üst üste (:) konur.
#   2. Koşula bağlı satırlar 4 boşluk içeriden başlar (girinti).
# ============================================================

yas = int(input("Yaşınız: "))

if yas >= 18:                           # >= : "büyük veya eşit mi?" (18 dahil)
    print("Ehliyet alabilirsiniz.")     # yalnızca koşul doğruysa çalışır
    print("Bol şans!")

print("Program bitti.")                 # en soldan başlıyor: her durumda çalışır

# Deneyin: 20 girin, sonra 15 girin. 15'te yalnızca "Program bitti." yazar.
