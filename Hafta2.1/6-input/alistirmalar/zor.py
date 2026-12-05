# ============================================================
# input: ZOR alıştırmalar  (PDF Bölüm 6.3, alıştırma 8-9)
# ============================================================

# --- 8. Kaç ay yaşadınız? ---
# Şu an 2026'nın 12. ayındayız.
dogum_yili = int(input("Doğum yılınızı giriniz: "))
dogum_ayi = int(input("Doğduğunuz ayı numara olarak giriniz (1-12): "))

toplam_ay = (2026 - dogum_yili) * 12 + (12 - dogum_ayi)
print(f"Yaklaşık {toplam_ay} aydır hayattasınız.")
# Toplam ayı tekrar yıl ve aya çeviriyoruz: 12'li gruplar = yıl, artan = ay
print(f"Yani {toplam_ay // 12} yıl {toplam_ay % 12} ay.")
# Örnek: 1990, 5. ay -> 36 yıl * 12 + 7 ay = 439 ay -> 36 yıl 7 ay
print("*" * 30 + "\n")

# --- 9. Taksit ---
fiyat = int(input("Fiyatı giriniz: "))
taksit = int(input("Taksit sayısını giriniz: "))
taksit_tutari = fiyat // taksit                 # her taksit tam TL
son_taksit = taksit_tutari + fiyat % taksit     # artan para son taksite eklenir
print(f"{taksit - 1} taksit {taksit_tutari} TL, son taksit {son_taksit} TL")
# Örnek: 1000 TL, 3 taksit -> 333 + 333 + 334
