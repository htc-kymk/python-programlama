# ============================================================
# 1.3 Girdi kontrolü, döngüyle  (PDF Bölüm 1.3)
# Dün: geçersizse "Hata" yaz ve bitir (if).
# Bugün: geçerli girilene kadar TEKRAR SOR (while). Tek fark if -> while.
# Dünkü ödev: Problem 1 (video süresi)
# ============================================================

metin = input("Toplam saniye: ")

while not metin.isdigit():               # geçersiz olduğu sürece
    print("Geçersiz süre, tekrar deneyin.")
    metin = input("Toplam saniye: ")     # DİKKAT: tekrar sormazsak sonsuz döngü!

# Buraya gelindiyse metin kesinlikle tam sayı
toplam = int(metin)
saat = toplam // 3600
kalan = toplam % 3600
print(f"{saat} saat, {kalan // 60} dakika, {kalan % 60} saniye")

# Test: -5 -> tekrar, 2,5 -> tekrar, 3665 -> 1 saat, 1 dakika, 5 saniye
