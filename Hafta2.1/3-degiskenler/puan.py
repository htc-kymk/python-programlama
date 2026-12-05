# ============================================================
# 3.2 Kutunun içindeki bilgi değişebilir  (PDF Bölüm 3.2)
# Kutuya yeni değer koyarsak eskisi silinir, yerine yenisi gelir.
# ============================================================

puan = 10
print(puan)          # 10

puan = 25            # kutudaki 10 çıktı, yerine 25 girdi
print(puan)          # 25

puan = puan + 5      # sağdan sola oku: kutudaki puanı al (25), 5 ekle, aynı kutuya koy
print(puan)          # 30
