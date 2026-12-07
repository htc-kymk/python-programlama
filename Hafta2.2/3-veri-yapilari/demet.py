# ============================================================
# 3.2 Demet (tuple)  (PDF Bölüm 3.2)
# Normal parantez ( ) ile yazılır, oluşturulduktan sonra DEĞİŞTİRİLEMEZ.
# Hiç değişmemesi gereken bilgiler: koordinat, haftanın günleri, doğum tarihi.
# ============================================================

koordinat = (39.93, 32.85)          # Ankara: enlem, boylam
print(koordinat[0])                 # indeksle okuma listedeki gibi -> 39.93

enlem, boylam = koordinat           # demeti iki kutuya aç
print(f"Enlem: {enlem}, Boylam: {boylam}")

# Hatayı göstermek için aşağıdaki satırın başındaki # işaretini kaldırın:
# koordinat[0] = 41.0               # HATA: demet değiştirilemez
# -> TypeError: 'tuple' object does not support item assignment
