# ============================================================
# 1.1 Örnek: Doğru şifre girilene kadar sor  (PDF Bölüm 1.1)
# Kaç kez soracağımızı BİLMİYORUZ -> for değil while.
# ============================================================

sifre = ""                          # döngüye girebilmek için boş başlatıyoruz

while sifre != "python123":         # şifre yanlış olduğu sürece
    sifre = input("Şifreyi girin: ")

print("Giriş başarılı!")

# sifre = "" satırını silersek ne olur?
# -> NameError: while ilk satırda sifre'ye bakıyor ama kutu henüz yok.
# Test: abc -> tekrar sorar, python -> tekrar sorar, python123 -> Giriş başarılı!
