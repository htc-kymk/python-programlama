# ============================================================
# input: KOLAY alıştırmalar  (PDF Bölüm 6.2 alıştırma 1-3, Bölüm 6.3 alıştırma 4)
# ============================================================

# --- 1. Yaş hesabı ---
dogum_yili = int(input("Doğum yılınızı giriniz: "))
print(f"Yaşınız: {2026 - dogum_yili}")
print("*" * 30 + "\n")

# --- 2. İsim ve yemek: metin olduğu için int() yok ---
ad = input("Adınızı giriniz: ")
yemek = input("En sevdiğiniz yemek nedir? ")
print(f"{ad} en çok {yemek} sever.")
print("*" * 30 + "\n")

# --- 3. Fiyat x adet ---
urun_fiyat = int(input("Ürünün fiyatını giriniz: "))
urun_adet = int(input("Adet giriniz: "))
print(f"Ödeyeceğiniz toplam tutar: {urun_adet * urun_fiyat} TL")
print("*" * 30 + "\n")

# --- 4. Birim çevirici: ondalıklı sayı için float() ---
km = float(input("Kilometre değeri giriniz: "))
mil = km * 0.62
print(f"{km} kilometre, {mil} mile eşittir.")
# DİKKAT: 2,5 değil 2.5 yazılmalı.
