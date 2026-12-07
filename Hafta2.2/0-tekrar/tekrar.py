# ============================================================
# 0. Dünün kısa tekrarı  (PDF Bölüm 0)
# Tek programda dünün her şeyi: değişken, if/elif/else, and, % ve //
# ============================================================

puan = 72

if puan >= 85:
    print("Pekiyi")
elif puan >= 70 and puan % 2 == 0:     # 72 >= 70 doğru VE 72 çift -> bu dal çalışır
    print("İyi ve çift")
else:
    print("Geçer")

print(puan // 10, puan % 10)           # 72 // 10 = 7 (onlar), 72 % 10 = 2 (birler)

