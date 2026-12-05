# ============================================================
# 8.3 "Geçersizse dur": kontrol önce, hesap sonra  (PDF Bölüm 8.3)
# Föydeki "Değilse hata göster ve bitir" = if / else.
# Hata Hayır yoluna, algoritmanın geri kalanı else bloğunun içine (4 boşluk).
# ============================================================

# --- 1. Hatayı en üste yazmak (not ile) ---
saniye_metin = input("Toplam saniye: ")

if not saniye_metin.isdigit():        # not: "rakamlardan oluşmuyorsa"
    print("Hata: geçersiz süre")      # Hayır yolu: burada biter
else:
    toplam = int(saniye_metin)        # Evet yolu: algoritmanın geri kalanı
    print(f"{toplam} saniye girdiniz.")
    # ... diğer adımlar da buraya, aynı hizada (4 boşluk içeride)

print("*" * 30 + "\n")

# --- 2. İç içe if: önce tam sayı mı, sonra aralıkta mı? ---
saat_metin = input("Kaç saat kaldınız? (1-24): ")

if not saat_metin.isdigit():
    print("Hata: geçersiz süre")
else:
    saat = int(saat_metin)
    if saat < 1 or saat > 24:         # 4 boşluk içeride
        print("Hata: geçersiz süre")  # 8 boşluk içeride
    else:
        print(f"{saat} saat, tamam.")

# NOT: PDF'te iki örnek de aynı "metin" değişkenini kullanıyor (ayrı programlar oldukları için).
# Burada aynı dosyada oldukları için her girdinin kendi değişkeni var.
# DİKKAT: Kontrolü ve int() çevirmeyi hep AYNI değişken üzerinde yapın.
# Deneyin: 8 -> tamam, 30 -> hata, -3 -> hata, 2,5 -> hata
