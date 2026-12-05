# ============================================================
# Karar yapıları: ORTA alıştırmalar  (PDF Bölüm 7.6, alıştırma 4-6)
# ============================================================

# --- 4. Ne giyeyim? ---
# 25'ten fazlaysa "Tişört giy", 10 ile 25 arasındaysa "Hırka al", 10'dan azsa "Mont giy".
hava = int(input("Havanın derecesini giriniz: "))

if hava > 25:
    print("Tişört giy.")
elif hava >= 10:          # buraya geldiysek hava zaten 25 veya altında
    print("Hırka al.")
else:
    print("Mont giy.")
# NOT: elif hava >= 10 and hava <= 25 de doğru çalışır, ama "<= 25" gereksizdir:
# ilk koşul yanlışsa hava zaten 25'ten büyük değildir.
# Sınır değerleri deneyin: 25 -> Hırka, 10 -> Hırka, 9 -> Mont.

# --- 5. İndirim ---
# Tutar 500 TL'den FAZLAYSA %10 indirim. ("fazla" -> >, 500 dahil değil)
tutar = float(input("Alışveriş tutarını giriniz: "))

if tutar > 500:
    indirim = tutar * 10 / 100
    print(f"Ödenecek tutar: {tutar - indirim} TL")
else:
    print("İndirim için 500 TL'yi geçmelisiniz.")

# --- 6. Not aralığı: tek if ve and ---
sinav_notu = int(input("Sınav notunu giriniz: "))

if sinav_notu >= 0 and sinav_notu <= 100:    # ikisi de dahil -> >= ve <=
    print("Geçerli not")
else:
    print("Geçersiz not")
# Aynı şey or ile: if sinav_notu < 0 or sinav_notu > 100: print("Geçersiz not")
