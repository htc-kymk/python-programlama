# ============================================================
# 8.4 Sırayla kontrol: ilk ret nedeni  (PDF Bölüm 8.4)
# Anlatırken: Şartlar belirli bir sırayla kontrol edilir ve ilk
# sağlanmayan şartta durulur. Bu, elif zincirinin ta kendisidir:
# Python ilk doğru koşulu çalıştırır, aşağısına bakmaz.
# ============================================================

uye = input("Kütüphane üyeliğiniz var mı? (evet/hayır): ")
gecikme = input("Geciken kitabınız var mı? (evet/hayır): ")
elindeki = int(input("Şu an elinizde kaç kitap var? "))

if uye == "hayır":
    print("Ret: önce üye olmalısınız.")
elif gecikme == "evet":
    print("Ret: önce geciken kitabı iade ediniz.")
elif elindeki >= 3:
    print("Ret: aynı anda en fazla 3 kitap alabilirsiniz.")
else:
    print("Kitabı alabilirsiniz.")

