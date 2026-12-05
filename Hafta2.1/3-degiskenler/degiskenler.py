# ============================================================
# 3. Değişkenler: bilgiyi saklamak  (PDF Bölüm 3 - 3.1)
# Değişken, üzerinde etiket yazan bir kutudur.
# isim = "Ayşe"  ->  "sağdaki bilgiyi, soldaki isimli kutuya koy" diye okunur.
# = işareti matematikteki "eşittir" değil, "koy" demektir.
# ============================================================

isim = "Ayşe"
yas = 28
sehir = "Ankara"

# --- 3.1 Kutudaki bilgiyi kullanmak: adını yazmak yeterli ---
print(isim)              # Ayşe
print(yas)               # 28
print("Merhaba", isim)   # Merhaba Ayşe

# DİKKAT: Tırnak işaretine çok dikkat!
print(isim)              # kutunun İÇİNDEKİNİ yazar  -> Ayşe
print("isim")            # tırnak içindekini AYNEN yazar -> isim
# Tırnak, Python'a "bunu olduğu gibi yaz, kutu adı olarak düşünme" der.
