# ============================================================
# 10. Sınıf alıştırması: Hata avı  (PDF Bölüm 10)
# Hata mesajını SONDAN okuyun: son satır NE olduğunu, "line" yazan satır NEREDE olduğunu söyler.
# Hatalı halleri yorum satırında. Birini açıp çalıştırın, sonra düzeltilmiş halini gösterin.
#
#   SyntaxError        yazım hatası (tırnak/parantez, : unutmak, == yerine =)
#   IndentationError   girinti hatası
#   NameError          bu isimde değişken yok (yazım yanlışı)
#   TypeError          uyumsuz tipler ("5" + 3)
#   ValueError         değer çevrilemiyor (int("on"))
#   ZeroDivisionError  sıfıra bölme
# ============================================================

# --- 1 ---  NameError: name 'isin' is not defined
# isim = "Ali"
# print(isin)
isim = "Ali"
print(isim)

# --- 2 ---  TypeError: can only concatenate str (not "int") to str
# yas = input("Yaş: ")
# print(yas + 1)
yas = int(input("Yaş: "))
print(yas + 1)

# --- 3 ---  IndentationError: expected an indented block
# x = 5
# if x > 3:
# print("büyük")
x = 5
if x > 3:
    print("büyük")

# --- 4 ---  ValueError: invalid literal for int() with base 10: 'on'
# sayi = int("on")
sayi = int("10")
print(sayi)

# --- 5 ---  ZeroDivisionError: division by zero
# print("Sonuç:", 10 / 0)
bolen = 0
if bolen != 0:
    print("Sonuç:", 10 / bolen)
else:
    print("Sıfıra bölünemez.")
