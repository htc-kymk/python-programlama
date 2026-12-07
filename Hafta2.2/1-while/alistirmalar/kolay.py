# ============================================================
# while: KOLAY alıştırmalar  (PDF Bölüm 1.3, alıştırma 1-2)
# ============================================================

# --- 1. Geri sayım ---
# while ile 10'dan 1'e geri say, sonunda "Başla!" yaz.
sayac = 10
while sayac >= 1:          # 1 de yazılsın diye >= 1 (ya da > 0)
    print(sayac)
    sayac -= 1             # geri sayımda AZALTIYORUZ
print("Başla!")
print("*" * 30 + "\n")

# --- 2. Selamlama ---
# Adını ve kaç kez selamlanmak istediğini sor, o kadar "Merhaba (isim)!" yaz.
isim = input("Adın ne? ")
kac = int(input("Kaç kez selamlayayım? "))
sayac = 0
while sayac < kac:         # 0'dan başlayınca < kac tam kac tur döner
    print(f"Merhaba {isim}!")
    sayac += 1
