# ============================================================
# 7.6 and: iki şartın İKİSİ DE doğru olmalı  (PDF Bölüm 7.6)
# Föydeki VE = Python'da and
# ============================================================

yas = int(input("Yaşınız: "))
bilet = input("Biletiniz var mı? (evet/hayır): ")   # metin: int() yok

if yas >= 18 and bilet == "evet":
    print("Konsere girebilirsiniz.")
else:
    print("Giriş yapamazsınız.")    # şartlardan biri bile yanlışsa buraya düşer

# Deneyin: (25, evet) -> girer. (25, hayır) ve (15, evet) -> giremez.
