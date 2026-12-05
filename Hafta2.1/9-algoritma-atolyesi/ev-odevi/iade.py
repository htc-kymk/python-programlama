# ============================================================
# Problem 7: Ürün iade talebi  [Orta]  (PDF Bölüm 9.4, ev ödevi; Bölüm 8.4'teki kalıp)
# Şartlar: kayıt var, en fazla 14 gün, ürün kullanılmamış.
# Ret nedenleri SIRAYLA: kayıt -> süre -> kullanım. İlk ret nedeni gösterilir.
# Test (föy): 14,hayır,evet -> kabul   15,hayır,evet -> süre dolmuş
#             5,evet,evet -> kullanılmış   5,hayır,hayır -> kayıt yok
#             20,evet,hayır -> kayıt yok (ilk ret)   -1 -> Hata
# ============================================================

# 1. Girdi
gun_metin = input("Satın almadan bu yana kaç gün geçti? ")
kullanildi = input("Ürün kullanıldı mı? (evet/hayır): ")
kayit = input("Satın alma kaydı var mı? (evet/hayır): ")

# 2. Doğrula, 3.-6. sırayla kontrol et: elif zinciri ilk doğru koşulda durur
if not gun_metin.isdigit():
    print("Hata: geçersiz gün")
elif kullanildi != "evet" and kullanildi != "hayır":     # ne evet ne hayırsa
    print("Hata: evet ya da hayır yazın")
elif kayit != "evet" and kayit != "hayır":
    print("Hata: evet ya da hayır yazın")
elif kayit == "hayır":                                   # 1. ret nedeni
    print("Ret: satın alma kaydı yok")
elif int(gun_metin) > 14:                                # 2. ret nedeni (14. gün kabul)
    print("Ret: iade süresi dolmuş")
elif kullanildi == "evet":                               # 3. ret nedeni
    print("Ret: ürün kullanılmış")
else:
    print("İade kabul edildi")

# int(gun_metin) burada güvenli: ilk satırda isdigit() ile kontrol ettik,
# geçersizse zincir orada durdu.
