# ============================================================
# 5.2 Metnin içine değişken yerleştirmek: f-string  (PDF Bölüm 5.2)
# Tırnağın önüne f, değişkenler { } içine.
# ============================================================

isim = "Zeynep"
yas = 30

print(f"Benim adım {isim} ve {yas} yaşındayım.")
print(f"Seneye {yas + 1} yaşında olacağım.")   # { } içinde hesap da yapılabilir

# DİKKAT: f harfi unutulursa ekranda {isim} aynen yazar:
print("Benim adım {isim}")
