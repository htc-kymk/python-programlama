# ============================================================
# 1.2 break: Döngüden çıkmak  (PDF Bölüm 1.2)
# Kullanıcı "q" yazana kadar sayıları topla.
# while True kendiliğinden bitmez; çıkışı break ile biz yaparız.
# ============================================================

toplam = 0

while True:                      # kendiliğinden bitmeyen döngü
    giris = input("Sayı girin (çıkmak için q): ")
    if giris == "q":
        break                    # döngüden çık, aşağıdaki print'e atla
    toplam += int(giris)         # toplam = toplam + int(giris)

print(f"Toplam: {toplam}")

# Test: 10, 25, q -> Toplam: 35
# DİKKAT: "q" kontrolü int()'ten ÖNCE olmalı. Önce int("q") yapılırsa ValueError.
