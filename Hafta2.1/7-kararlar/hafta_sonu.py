# ============================================================
# 7.6 or: şartlardan EN AZ BİRİ doğruysa yeter  (PDF Bölüm 7.6)
# Föydeki VEYA = Python'da or
# ============================================================

gun = input("Bugün hangi gün? ")

if gun == "cumartesi" or gun == "pazar":
    print("Hafta sonu, kurs günü!")
else:
    print("Hafta içi.")

# SIK HATA: if gun == "cumartesi" or "pazar":  -> her zaman doğru çıkar!
# or işaretinin iki yanında da tam bir karşılaştırma olmalı.
# Not: Python büyük/küçük harfe dikkat eder; "Pazar" yazılırsa hafta içi der.
