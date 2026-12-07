# ============================================================
# 7. Sınıf alıştırması: Hata avı  (PDF Bölüm 7)
# Hatalı halleri yorum satırında. Göstermek için birini açıp çalıştırın,
# hata mesajını SONDAN okuyun: son satır türü, "line" yazan satır yeri söyler.
# Altında düzeltilmiş halleri çalışıyor.
# ============================================================

# --- 1 ---  SyntaxError: expected ':'
# for i in range(3)
#     print(i)
for i in range(3):            # for satırının sonunda : olmalı
    print(i)
print("*" * 30)

# --- 2 ---  NameError: name 'sayac' is not defined
# while sayac < 3:
#     print(sayac)
sayac = 0                     # kutu önce oluşturulmalı
while sayac < 3:
    print(sayac)
    sayac += 1                # ve döngüde değişmeli (yoksa sonsuz döngü!)
print("*" * 30)

# --- 3 ---  TypeError: '>' not supported between instances of 'str' and 'int'
# tahmin = input("Tahmin: ")
# if tahmin > 10:
#     print("Büyük")
tahmin = int(input("Tahmin: "))   # input hep metin verir, int() ile sayıya çevir
if tahmin > 10:
    print("Büyük")
print("*" * 30)

# --- 4 ---  Hata vermez ama sonuç yanlış (6 yerine 3 yazar)
# for i in range(1, 4):
#     toplam = 0              # her turda sıfırlanıyor!
#     toplam = toplam + i
# print(toplam)
toplam = 0                    # başlangıç değeri döngüden ÖNCE
for i in range(1, 4):
    toplam = toplam + i
print(toplam)                 # 6

# Hata ayıklama ipucu: döngünün içine print("kontrol:", i, toplam) ekleyin;
# bu, iz tablosunun otomatik halidir.
