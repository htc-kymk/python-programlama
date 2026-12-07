# ============================================================
# 2.1 Kalıp 1: Toplayıcı  (PDF Bölüm 2.1)
# Soru: "Toplamı ne?"  Önce: toplam = 0   İçinde: toplam = toplam + x
# ============================================================

toplam = 0                      # 1. Döngüden önce: boş kutu

for sayi in range(1, 101):
    toplam = toplam + sayi      # 2. Her turda kutuya ekle

print(f"1'den 100'e kadar toplam: {toplam}")    # 3. Döngüden sonra: sonucu yaz

# Beklenen: 5050
# DİKKAT: toplam = 0 döngünün İÇİNE yazılırsa her turda sıfırlanır, sonuç 100 çıkar.
# DİKKAT: print döngünün içine (girintili) yazılırsa 100 satır yazdırır.
