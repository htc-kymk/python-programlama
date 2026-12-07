# ============================================================
# Fonksiyonlar: KOLAY alıştırmalar  (PDF Bölüm 4.4, alıştırma 1-3)
# ============================================================

# --- 1. Çizgi: parametresiz, return'süz en basit fonksiyon ---
def cizgi():
    print("=" * 30)

cizgi()
print("Ayşe Kaya")
print("Yazılım Geliştirici")
print("Ankara")
cizgi()
# Dünkü kartvizit: "=" * 30 iki kez yazılıyordu; şimdi tek yerde. Çizgiyi "-" yapmak
# için yalnızca fonksiyonun içini değiştirmek yeter.
print("*" * 30 + "\n")

# --- 2. Kare: return ile sonuç döndürmek ---
def kare(x):
    return x * x

for i in range(1, 6):
    print(f"{i} sayısının karesi: {kare(i)}")
# Beklenen: 1, 4, 9, 16, 25
print("*" * 30 + "\n")

# --- 3. Selam: iki parametre ---
def selamla(isim, sehir):
    print(f"Merhaba {isim}! Şehrin: {sehir}")

selamla("Ayşe", "Ankara")
selamla("Can", "İzmir")
# selamla("Ankara", "Ayşe") yazarsak? -> "Merhaba Ankara! Şehrin: Ayşe"
# Değerler parametrelere SIRAYLA yerleşir.
