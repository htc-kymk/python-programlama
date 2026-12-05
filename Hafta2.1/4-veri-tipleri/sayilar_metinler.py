# ============================================================
# 4. Veri tipleri  (PDF Bölüm 4.1 - 4.3)
#   int   -> tam sayı       (28)
#   float -> ondalıklı sayı (1.65)  -> virgül değil NOKTA kullanılır
#   str   -> metin          ("Ayşe") -> her zaman tırnak içinde
#   bool  -> doğru/yanlış   (True / False)
# ============================================================

# --- 4.1 Sayılar ---
yas = 28              # tam sayı
boy = 1.65            # ondalıklı sayı

print(yas + 2)        # 30
print(boy * 100)      # 165.0
# DİKKAT: 1,65 değil 1.65

# --- 4.2 Metinler ---
isim = "Ayşe"
mesaj = "Bugün hava çok güzel!"
telefon = "0546 555 5555"     # telefonla hesap yapmayız, o yüzden metin

print(mesaj)

# --- 4.3 En önemli fark: 5 ile "5" aynı şey değil ---
print(5 + 3)        # iki sayı: toplar -> 8
print("5" + "3")    # iki metin: yan yana yapıştırır -> 53

ad = "Ali"
soyad = "Kaya"
print(ad + " " + soyad)    # aralarına boşluk koyarak birleştir -> Ali Kaya
print("ha" * 3)            # metni 3 kez tekrarla -> hahaha
