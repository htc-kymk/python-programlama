# ============================================================
# 4.4 Örnek: bir algoritmayı fonksiyon yapmak  (PDF Bölüm 4.4)
# Dünkü Problem 6 (otopark). Fonksiyon olunca föydeki test tablosunu
# tek seferde, bir for döngüsüyle deneyebiliyoruz.
# ============================================================

def otopark_ucreti(saat):
    ucret = 50 + (saat - 1) * 30     # ilk saat 50, sonrakiler 30
    if ucret > 250:                  # günlük üst sınır
        ucret = 250
    return ucret

for saat in [1, 4, 8, 12]:           # föydeki test girdileri
    print(f"{saat} saat: {otopark_ucreti(saat)} TL")

# Beklenen: 50, 140, 250, 250
# İpucu: Girdi kontrolü (input, isdigit) fonksiyonun DIŞINDA kalır;
# fonksiyon yalnızca hesabı yapar. Bu yüzden test etmesi çok kolay.
