# ============================================================
# 3.5 Hangisini ne zaman kullanırım?  (PDF Bölüm 3.5)
#   Sıralı, eklenip silinecek       -> Liste   [ ]
#   Hiç değişmeyecek                -> Demet   ( )
#   Her değerden yalnızca bir tane  -> Küme    { }
#   Adıyla (anahtarıyla) ulaşılacak -> Sözlük  {anahtar: değer}
#
# Sınıf alıştırması: Hangi yapı? Cevaplar aşağıda, örnek kodla.
# ============================================================

# a) Haftanın günleri -> DEMET (hiç değişmez)
gunler = ("Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz")

# b) Sınıftaki öğrencilerin notları -> LİSTE (sıralı, eklenir, aynı not tekrar edebilir)
notlar = [85, 70, 92, 70]

# c) Ürün adı -> fiyat -> SÖZLÜK
fiyatlar = {"çay": 15, "simit": 20}

# d) Etkinliğe gelen farklı kişiler (kimse iki kez sayılmasın) -> KÜME
gelenler = {"Ali", "Ece", "Ali"}       # Ali bir kez tutulur

# e) Öğrencinin adı -> telefon numarası -> SÖZLÜK
telefonlar = {"Ayşe": "0532 111 22 33"}

print(gunler[0], notlar, fiyatlar["çay"], len(gelenler), telefonlar["Ayşe"])
# Pzt [85, 70, 92, 70] 15 2 0532 111 22 33
