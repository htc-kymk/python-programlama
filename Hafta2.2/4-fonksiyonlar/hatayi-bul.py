# ============================================================
# 4.4 Sınıf alıştırması: Hatayı bul  (PDF Bölüm 4.4)
# Hatalı halleri yorum satırında; açıp çalıştırarak gösterebilirsiniz.
# ============================================================

# --- 1 ---  NameError: name 'selamla' is not defined
# selamla("Ali")
#
# def selamla(isim):
#     print("Merhaba", isim)
# Neden? Python yukarıdan aşağıya okur; çağırdığı anda fonksiyon henüz tanımlı değil.

def selamla(isim):            # önce tanımla
    print("Merhaba", isim)

selamla("Ali")                # sonra çağır

# --- 2 ---  TypeError: alan() missing 1 required positional argument: 'uzun'
# def alan(kisa, uzun):
#     return kisa * uzun
#
# print(alan(4))
# Neden? Fonksiyon iki parametre bekliyor, bir değer verilmiş.

def alan(kisa, uzun):
    return kisa * uzun

print(alan(4, 7))             # 28
