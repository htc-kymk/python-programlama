# ============================================================
# Fonksiyonlar: ORTA alıştırmalar  (PDF Bölüm 4.4, alıştırma 4-6)
# ============================================================

# --- 4. Çift mi? True / False döndüren fonksiyon ---
def cift_mi(sayi):
    return sayi % 2 == 0          # karşılaştırmanın sonucu zaten True ya da False

for sayi in range(1, 11):
    if cift_mi(sayi):             # if cift_mi(sayi) == True ile aynı
        print(f"{sayi} çift")
    else:
        print(f"{sayi} tek")
# Uzun hali de doğru: if sayi % 2 == 0: return True  else: return False
print("*" * 30 + "\n")

# --- 5. Harf notu: dünkü elif zinciri, print yerine return ---
def harf_notu(not_):
    if not_ >= 85:
        return "AA"               # return'de fonksiyon biter, aşağısına bakılmaz
    elif not_ >= 70:
        return "BA"
    elif not_ >= 60:
        return "BB"
    elif not_ >= 50:
        return "CC"
    else:
        return "FF"

for n in [90, 73, 65, 52, 40]:
    print(n, harf_notu(n))
# Beklenen: AA, BA, BB, CC, FF
print("*" * 30 + "\n")

# --- 6. Ortalama: listeyi parametre olarak vermek ---
def ortalama(liste):
    if len(liste) == 0:           # boş listede sum / 0 -> ZeroDivisionError
        return 0
    return sum(liste) / len(liste)

print(ortalama([85, 70, 92, 64, 78]))   # 77.8
print(ortalama([]))                     # 0
