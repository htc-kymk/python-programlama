# ============================================================
# 7.4 elif: birden fazla durum  (PDF Bölüm 7.4)
# Anlatırken: Python koşulları yukarıdan aşağıya kontrol eder,
# İLK doğru olanı çalıştırır ve gerisine bakmaz.
# Bu yüzden büyük eşikten küçüğe doğru sıralıyoruz.
# ============================================================

not_ = int(input("Sınav notunuz (0-100): "))
# "not" Python'un kendi kelimesi (and/or/not), bu yüzden değişkene not_ dedik.

if not_ >= 85:
    harf = "AA"
elif not_ >= 70:        # buraya geldiysek not zaten 85'ten küçük
    harf = "BA"
elif not_ >= 60:
    harf = "BB"
elif not_ >= 50:
    harf = "CC"
else:                   # hiçbiri doğru değilse
    harf = "FF"

print(f"Harf notunuz: {harf}")

# if not_ >= 50 en üste yazılsaydı 90 alan kişi ne alırdı? (CC)
