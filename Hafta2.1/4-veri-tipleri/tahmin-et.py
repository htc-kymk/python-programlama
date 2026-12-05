# ============================================================
# 4. Tahmin et ve hatayı bul  (PDF Bölüm 4.5 alıştırma ve mor kutular)
# ============================================================

# --- Tahmin et: hangi tür? (önce kâğıda) ---
print(type(100))        # int
print(type("100"))      # str
print(type(3.5))        # float
print(type("Merhaba"))  # str
print(type(False))      # bool
print(type("False"))    # str  <- tırnak içinde!
print("2" + "2")        # 22
print(2 + 2)            # 4
print("*" * 30)

# --- Önce tahmin edin, sonra çalıştırın ---
print("3" * 3)          # 333
print(3 * 3)            # 9
print("3" + "3")        # 33
print(type(3.0))        # float
print(type("3.0"))      # str
print(10 > 20)          # False
print("*" * 30)

# --- Hangi türde saklamalıyız? (sözlü) ---
# Yaş: int | Boy: float | Telefon: str (hesap yapmayız, başta 0 var)
# Posta kodu: str | Ürün fiyatı: float | Plaka: str | "Abone mi?": bool

# --- Hatayı bul: neden hata veriyor? İki şekilde düzeltin ---
# print("Yaşım: " + 25)       # TypeError: metin + sayı yapılamaz
print("Yaşım: " + "25")       # 1. yol: sayıyı metin yap
print("Yaşım:", 25)           # 2. yol: virgül kullan
