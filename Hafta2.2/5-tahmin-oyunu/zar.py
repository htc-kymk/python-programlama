# ============================================================
# 5.1 Yeni bir araç: random  (PDF Bölüm 5.1)
# import random -> Python'un hazır rastgele sayı aracını programa dahil eder.
# import satırı dosyanın EN BAŞINA yazılır.
# ============================================================

import random

zar = random.randint(1, 6)    # 1 ile 6 arasında (İKİSİ DE DAHİL) rastgele tam sayı
print(f"Zar: {zar}")

# Her çalıştırmada farklı sonuç çıkar. Birkaç kez çalıştırın.
# Düşünelim 1: randint(1, 6) 0 üretemez, 6 üretebilir. (range'den farklı: bitiş DAHİL!)
