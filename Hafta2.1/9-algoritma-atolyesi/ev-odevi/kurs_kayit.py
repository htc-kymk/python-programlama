# ============================================================
# Problem 9: Kurs kayıt ve bekleme listesi  [Zor]  (PDF Bölüm 9.4, ev ödevi)
# Kayıt ile bekleme listesine girmek farklı işlemlerdir.
# Boş yer YALNIZCA kesin kayıtta 1 azalır; ret ve beklemede değişmez.
# Test (föy): tamam,yok,1 -> kayıt, 0 yer   tamam,yok,0 -> bekleme, 0 yer
#             eksik,yok,2 -> ret eğitim, 2 yer   tamam,var,2 -> ret kayıtlı, 2 yer   -1 -> Hata
# ============================================================

# 1. Girdi
egitim = input("Ön koşul eğitimi tamamlandı mı? (evet/hayır): ")
kayitli = input("Aday zaten kayıtlı mı? (evet/hayır): ")
bos_metin = input("Boş yer sayısı: ")

# 2. Girdi kontrolü
if not bos_metin.isdigit():
    print("Hata: geçersiz kontenjan")
elif egitim != "evet" and egitim != "hayır":
    print("Hata: evet ya da hayır yazın")
elif kayitli != "evet" and kayitli != "hayır":
    print("Hata: evet ya da hayır yazın")
else:
    bos_yer = int(bos_metin)

    # 3.-5. Sırayla karar
    if kayitli == "evet":
        print("Ret: aday zaten kayıtlı")
    elif egitim == "hayır":
        print("Ret: gerekli eğitim eksik")
    elif bos_yer > 0:
        bos_yer = bos_yer - 1          # yalnızca kesin kayıtta azalır
        print("Kayıt oluşturuldu")
    else:
        print("Bekleme listesine eklendi")   # boş yer değişmez

    # 6. Boş yeri göster: if/elif zincirinin DIŞINDA, her durumda çalışır
    print(f"Boş yer: {bos_yer}")
