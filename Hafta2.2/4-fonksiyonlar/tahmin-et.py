# ============================================================
# 4.4 Önce tahmin edin, sonra çalıştırın  (PDF Bölüm 4.4, mor kutu)
# ============================================================

# --- 1 ---
def ikiyle_carp(x):
    return x * 2

print(ikiyle_carp(5) + ikiyle_carp(1))
# Cevap: 12   (10 + 2)
print("*" * 30)

# --- 2 ---
def merhaba():
    print("Merhaba")

print("Bitti")
# Cevap: yalnızca "Bitti". Fonksiyon tanımlandı ama hiç ÇAĞRILMADI.
print("*" * 30)

# --- 3 --- 
def topla(a, b):
    print(a + b)

sonuc = topla(2, 3)
print(sonuc)
# Cevap: önce 5, sonra None
# topla sonucu ekrana YAZIYOR ama return ETMİYOR. sonuc kutusu boş kalıyor (None = hiçbir şey).
# Düzeltme: print(a + b) yerine return a + b
