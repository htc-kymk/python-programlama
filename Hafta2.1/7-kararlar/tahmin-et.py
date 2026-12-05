# ============================================================
# 7. Önce tahmin edin, sonra çalıştırın  (PDF Bölüm 7.5 ve 7.6, mor kutular)
# ============================================================

# --- Karşılaştırmalar: True mu False mu? ---
print(5 == 5.0)            # a) True  (değer aynı)
print("5" == 5)            # b) False (metin ile sayı eşit olamaz)
print("elma" == "Elma")    # c) False (büyük/küçük harf farklı)
print(3 != 4)              # d) True
print(10 >= 10)            # e) True  (eşit de olur)
print("*" * 30)

# --- Her program ne yazdırır? ---
sicaklik = 18

if sicaklik > 25:
    print("Sıcak")
elif sicaklik > 15:
    print("Ilık")
else:
    print("Soğuk")
# Cevap: Ilık.  Ek soru: 25 olsaydı -> Ilık (25 > 25 yanlış), 15 olsaydı -> Soğuk
print("*" * 30)

yas = 15

if yas >= 18:
    print("A")
print("B")
# Cevap: yalnızca B (print("B") girintili değil, her zaman çalışır)
print("*" * 30)

# --- and / or: yas = 70, uye = "hayır" ---
yas = 70
uye = "hayır"
print(yas >= 65 and uye == "evet")   # a) False (ikinci şart yanlış)
print(yas >= 65 or uye == "evet")    # b) True  (biri doğru yeter)
print(yas < 12 or yas >= 65)         # c) True
print(not yas > 18)                  # d) False (70 > 18 True, not ile False)
print(yas > 18 and yas < 30)         # e) False

# Föyden: "Ortalama en az 60 VE final en az 50"
# -> if ortalama >= 60 and final >= 50:
