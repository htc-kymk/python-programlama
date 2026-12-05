# ============================================================
# Hesap: ORTA alıştırmalar  (PDF Bölüm 5.2 alıştırma 2, Bölüm 5.3 alıştırma 3-5)
# ============================================================

# --- 5.2 / 2. Çevre ---
kisa_kenar = 4
uzun_kenar = 7
cevre = 2 * (kisa_kenar + uzun_kenar)
print(f"Dikdörtgenin çevresi: {cevre}")     # 22
print("*" * 30 + "\n")

# --- 5.3 / 3. Restoran hesabı ---
hesap = 840
bahsis = hesap * 10 / 100          # %10 bahşiş -> 84.0
bahsisli_toplam = hesap + bahsis   # 924.0
kisi_basi = bahsisli_toplam / 4    # 231.0
print(f"Bahşiş: {bahsis}, Toplam: {bahsisli_toplam}, Kişi başı: {kisi_basi}")
print("*" * 30 + "\n")

# --- 5.3 / 4. Dakika ---
sn = 125
dakika = sn // 60     # kaç tam dakika? -> 2
kalan_sn = sn % 60    # artan saniye    -> 5
print(f"{dakika} dakika {kalan_sn} saniye")
print("*" * 30 + "\n")

# --- 5.3 / 5. Para üstü ---
para = 87
yirmilik = para // 20   # 87 içinde kaç tane 20 var? -> 4
kalan = para % 20       # geriye kalan -> 7
print(f"{yirmilik} tane 20'lik, {kalan} TL kalır")
# DİKKAT: Sıra önemli. 20 // 87 yazılırsa "20'nin içinde kaç 87 var?" olur -> 0
