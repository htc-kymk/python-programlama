# ============================================================
# 3.1 Liste  (PDF Bölüm 3.1)
# Köşeli parantez [ ], virgülle ayrılır. Sıralı, değiştirilebilir.
# Her elemanın indeksi var ve SAYMA 0'DAN BAŞLAR.
#
#   Eleman:          "elma"  "armut"  "kiraz"  "muz"
#   İndeks:             0       1        2       3
#   Negatif indeks:    -4      -3       -2      -1
# ============================================================

meyveler = ["elma", "armut", "kiraz", "muz"]

print(meyveler[0])        # ilk eleman      -> elma
print(meyveler[-1])       # son eleman      -> muz
print(len(meyveler))      # eleman sayısı   -> 4

meyveler[1] = "çilek"     # elemanı değiştir (armut -> çilek)
meyveler.append("kivi")   # sona ekle
meyveler.remove("kiraz")  # sil (ilk bulduğunu)
print(meyveler)           # ['elma', 'çilek', 'muz', 'kivi']
print("muz" in meyveler)  # listede var mı? -> True

# Diğer işlemler (tahtaya):
#   liste.sort()                     küçükten büyüğe sıralar
#   sum(liste), min(liste), max(liste)   sayı listeleri için
# DİKKAT: 4 elemanlı listede son indeks 3. meyveler[4] -> IndexError
