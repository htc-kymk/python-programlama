# ============================================================
# Tahmin oyunu: KOLAY alıştırma  (PDF Bölüm 5.3, alıştırma 1)
# ============================================================

import random

# --- 1. Yazı tura ---
# 10 kez at, kaç yazı kaç tura? (1 = yazı, 2 = tura diyelim)
yazi = 0
tura = 0
for i in range(10):                    # i kullanılmıyor; sadece 10 kez dönsün
    if random.randint(1, 2) == 1:
        yazi += 1
    else:
        tura += 1
print(f"Yazı: {yazi}, Tura: {tura}")
# Kontrol: yazi + tura her zaman 10 olmalı.
