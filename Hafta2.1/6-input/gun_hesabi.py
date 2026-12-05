# ============================================================
# 6.3 Bir programı adım adım kurmak: Girdi -> İşlem -> Çıktı  (PDF Bölüm 6.3)
# Her programdan önce üç soru:
#   1. Girdi:  Kullanıcıdan ne almam gerekiyor?   -> yaş (sayı: int)
#   2. İşlem:  Bununla ne hesaplayacağım?         -> yaş x 365
#   3. Çıktı:  Ekrana ne yazacağım?               -> f-string ile cümle
# ============================================================

# 1. Girdi
yas = int(input("Kaç yaşındasınız? "))

# 2. İşlem
gun = yas * 365

# 3. Çıktı
print(f"Yaklaşık {gun} gündür hayattasınız!")

# Test: 28 -> 10220
