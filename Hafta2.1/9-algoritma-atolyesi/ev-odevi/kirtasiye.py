# ============================================================
# Problem 2: Kırtasiye baskı siparişi  [Kolay]  (PDF Bölüm 9.4, ev ödevi)
# Siyah-beyaz 2 TL/sayfa, renkli 5 TL/sayfa, dosyalama sipariş başına 10 TL.
# Test (föy): 12,4 -> 44 / 54 TL   0,5 -> 25 / 35 TL   10,0 -> 20 / 30 TL
#             0,0 -> en az bir sayfa   -1,2 ve 1,5 -> geçersiz
# ============================================================

# 1. Girdi
sb_metin = input("Siyah-beyaz sayfa sayısı: ")
renkli_metin = input("Renkli sayfa sayısı: ")

# 2. Girdi kontrolü
# DİKKAT: Burada "or" kullanılmalı. İkisinden BİRİ bile geçersizse hata vermeliyiz.
# "and" yazarsak ("abc", "3") girildiğinde kontrol geçer ve int("abc") programı çökertir.
if not sb_metin.isdigit() or not renkli_metin.isdigit():
    print("Hata: geçersiz sayfa sayısı")
else:
    sb = int(sb_metin)
    renkli = int(renkli_metin)

    if sb + renkli == 0:                  # ikisi birden 0 olamaz (biri 0 olabilir)
        print("Hata: sipariş için en az bir sayfa gerekli")
    else:
        # 3. Her baskı türünün bedeli
        sb_bedel = sb * 2
        renkli_bedel = renkli * 5

        # 4. Baskı bedeli
        baski = sb_bedel + renkli_bedel

        # 5. Dosyalama dahil toplam: 10 TL sayfa başına değil, BİR KEZ eklenir
        toplam = baski + 10

        print(f"Siyah-beyaz: {sb_bedel} TL, renkli: {renkli_bedel} TL")
        print(f"Baskı bedeli: {baski} TL")
        print(f"Dosyalama dahil toplam: {toplam} TL")
