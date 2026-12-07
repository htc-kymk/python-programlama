# ============================================================
# 3.1 Listeyi for ile dolaşmak  (PDF Bölüm 3.1)
# for, listenin elemanlarını sırayla tek tek verir.
# Bölüm 2.1'deki kalıplar listelerle de aynen çalışır.
# ============================================================

notlar = [85, 70, 92, 64, 78]

gecen = 0                         # sayaç
for n in notlar:                  # n sırayla 85, 70, 92, 64, 78 olur
    if n >= 75:
        gecen = gecen + 1

print(f"75 ve üzeri alan: {gecen} kişi")
print(f"Ortalama: {sum(notlar) / len(notlar)}")
print(f"En yüksek: {max(notlar)}, En düşük: {min(notlar)}")

# Beklenen: 3 kişi, 77.8, 92 ve 64
# Anlatırken: sum / max / min, dün elle yazdığımız toplayıcı ve en büyük kalıplarının hazır halleri.
