# ============================================================
# 6.1 Dikkat: input() her zaman METİN verir  (PDF Bölüm 6.1)
# Kullanıcı 25 yazsa bile Python bunu "25" olarak alır.
#   int(...)   -> tam sayıya çevirir       int("42")    -> 42
#   float(...) -> ondalıklı sayıya çevirir  float("3.5") -> 3.5
# Kural: sayıyla HESAP yapacaksanız int(input(...)), isim gibi metinse sadece input(...)
# ============================================================

# HATALI HALİ (göstermek için iki satırın başındaki # işaretini kaldırın):
# yas = input("Kaç yaşındasınız? ")
# print(yas + 1)     # TypeError: can only concatenate str (not "int") to str

yas = int(input("Kaç yaşındasınız? "))   # int() ile sayıya çeviriyoruz
print(f"10 yıl sonra {yas + 10} yaşında olacaksınız.")

# Test: 25 -> 35
