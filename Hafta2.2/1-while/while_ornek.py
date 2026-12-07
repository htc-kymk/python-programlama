# ============================================================
# 1.1 while: Koşul doğru olduğu sürece  (PDF Bölüm 1.1)
# while, if gibi bir koşula bakar. Farkı: koşul doğru olduğu SÜRECE
# bloğu tekrar tekrar çalıştırır.
# ============================================================

sayac = 1

while sayac <= 5:
    print(f"Sayaç: {sayac}")
    sayac = sayac + 1      # bu satır olmazsa döngü hiç bitmez!

print("Döngü bitti.")      # en solda: döngünün DIŞINDA, bir kez çalışır

# İz tablosu :
# Tur | sayac | sayac <= 5 ? | Ekrana yazılan
#  1  |   1   |    True      | Sayaç: 1
#  2  |   2   |    True      | Sayaç: 2
#  3  |   3   |    True      | Sayaç: 3
#  4  |   4   |    True      | Sayaç: 4
#  5  |   5   |    True      | Sayaç: 5
#  -  |   6   |    False     | Döngü biter -> "Döngü bitti."
#
# NOT: sayac = sayac + 1 yerine kısaca sayac += 1 yazılabilir. -= ve *= de var.
# DİKKAT: Program takılırsa terminalde Ctrl+C ile durdurulur.
