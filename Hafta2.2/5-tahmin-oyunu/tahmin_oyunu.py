# ============================================================
# 5.2 Mini proje: Sayı tahmin oyunu  (PDF Bölüm 5.2, evde)
# İki günün birleşimi: değişken, input, if/elif, while, sayaç, random
# ============================================================

import random

print("=" * 35)
print("   SAYI TAHMİN OYUNUNA HOŞ GELDİN")
print("=" * 35)

gizli_sayi = random.randint(1, 20)
deneme = 0          # sayaç
tahmin = 0          # döngüye girebilmek için gizli sayıya EŞİT OLMAYAN bir başlangıç

while tahmin != gizli_sayi:              # bilene kadar
    tahmin = int(input("Tahminin (1-20): "))
    deneme += 1

    if tahmin < gizli_sayi:
        print("Daha BÜYÜK bir sayı dene.")
    elif tahmin > gizli_sayi:
        print("Daha KÜÇÜK bir sayı dene.")
    # eşitse hiçbir şey yazma: döngü koşulu yanlış olur, döngü biter

print(f"Tebrikler! {gizli_sayi} sayısını {deneme} denemede buldun.")

# Düşünelim:
# 2. En akıllıca ilk tahmin 10: her cevap ihtimalleri yarıya indirir.
#    En kötü durumda 5 tahminde bulunur (20 -> 10 -> 5 -> 3 -> 2 -> 1).
# 3. tahmin = 0 silinirse -> NameError: while ilk satırda tahmin'e bakar ama kutu yok.
# Test kolaylığı: geçici olarak print(gizli_sayi) ekleyip sonra silebilirsiniz.
