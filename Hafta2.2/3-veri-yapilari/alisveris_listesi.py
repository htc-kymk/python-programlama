# ============================================================
# 3.6 Örnek: Alışveriş listesi uygulaması  (PDF Bölüm 3.6)
# Birleştiriyoruz: while + if/elif/else + for + liste
# Akış: menüyü göster -> seçimi al -> seçime göre işlem -> başa dön (4 ise çık)
# ============================================================

liste = []                                   # boş liste: döngüden ÖNCE

while True:
    print("\n1) Ekle  2) Sil  3) Göster  4) Çık")   # \n -> önce bir boş satır
    secim = input("Seçiminiz: ")

    if secim == "1":
        urun = input("Eklenecek ürün: ")
        liste.append(urun)
        print(f"{urun} eklendi.")
    elif secim == "2":
        urun = input("Silinecek ürün: ")
        if urun in liste:                    # DİKKAT: olmayanı remove etmek ValueError verir
            liste.remove(urun)
            print(f"{urun} silindi.")
        else:
            print("Bu ürün listede yok.")
    elif secim == "3":
        print("--- Alışveriş Listesi ---")
        for urun in liste:
            print("-", urun)
    elif secim == "4":
        print("Görüşmek üzere!")
        break
    else:
        print("Geçersiz seçim.")

# NOT: secim metin olarak karşılaştırılıyor ("1"), int() gerekmiyor;
# bu sayede "abc" yazılsa da program çökmez, "Geçersiz seçim." der.
# Test: 1 süt, 1 ekmek, 3, 2 peynir (yok), 2 süt, 3, 5 (geçersiz), 4
