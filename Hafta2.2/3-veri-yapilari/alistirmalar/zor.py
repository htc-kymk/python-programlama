# ============================================================
# Veri yapıları: ZOR alıştırmalar  (PDF Bölüm 3.6, alıştırma 7-9)
# ============================================================

# --- 7. Kelime sayacı ---
cumle = input("Bir cümle yazın: ")
sayac = {}                             # boş sözlük: kelime -> kaç kez
for kelime in cumle.split():           # split(): boşluklardan böl, liste yap
    if kelime in sayac:
        sayac[kelime] = sayac[kelime] + 1   # daha önce görüldüyse 1 artır
    else:
        sayac[kelime] = 1                   # ilk kez görüldüyse 1 ile başlat
for kelime, adet in sayac.items():
    print(f"{kelime}: {adet}")
# Test: "bir iki bir üç bir" -> bir: 3, iki: 1, üç: 1
# Anlatırken: sözlükteki her anahtar için ayrı bir sayaç tutuyoruz.
print("*" * 30 + "\n")

# --- 8. Birinci kim? ---
notlar = {"Ayşe": 85, "Can": 92, "Zeynep": 78}
birinci = ""
en_yuksek = -1                         # en büyük kalıbı
for isim, not_ in notlar.items():
    if not_ > en_yuksek:
        en_yuksek = not_
        birinci = isim                 # notla birlikte adı da hatırla
print(f"Birinci: {birinci} ({en_yuksek})")
# Beklenen: Birinci: Can (92)
# NOT: max(notlar.values()) yalnızca 92'yi verir, adı vermez. Bu yüzden kalıbı elle yazıyoruz.
print("*" * 30 + "\n")

# --- 9. Ortak arkadaşlar ---
ali = {"Can", "Ece", "Mert", "Deniz"}
ayse = {"Ece", "Deniz", "Selin"}
ortak = ali & ayse                     # & -> iki kümenin kesişimi
print(f"Ortak arkadaşlar: {sorted(ortak)}")
# Beklenen: ['Deniz', 'Ece']
# Ek bilgi: ali | ayse -> birleşim, ali - ayse -> yalnızca Ali'nin arkadaşları
