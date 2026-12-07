# ============================================================
# Veri yapıları: KOLAY alıştırmalar  (PDF Bölüm 3.6, alıştırma 1-3)
# ============================================================

# --- 1. Filmler ---
filmler = ["Babam ve Oğlum", "Eşkıya", "Vizontele", "Hababam Sınıfı", "G.O.R.A."]
print("İlk film:", filmler[0])
print("Son film:", filmler[-1])        # filmler[4] de olur ama -1 her uzunlukta çalışır
print("Film sayısı:", len(filmler))
print("*" * 30 + "\n")

# --- 2. Beş sayı ---
sayilar = []                           # boş liste
for i in range(1, 6):
    sayi = int(input(f"{i}. sayı: "))
    sayilar.append(sayi)               # her sayıyı sona ekle
print(sayilar)
print(f"Toplam: {sum(sayilar)}, Ortalama: {sum(sayilar) / len(sayilar)}")
# Test: 1 2 3 4 5 -> [1, 2, 3, 4, 5], 15, 3.0
print("*" * 30 + "\n")

# --- 3. Rehber ---
rehber = {"Ayşe": "0532 111 22 33", "Can": "0544 555 66 77", "Zeynep": "0505 999 88 77"}
isim = input("İsim: ")
if isim in rehber:                     # önce kontrol: yoksa KeyError olurdu
    print(rehber[isim])
else:
    print("Kayıtlı değil")
# DİKKAT: Büyük/küçük harf önemli: "ayşe" yazılırsa "Kayıtlı değil".
