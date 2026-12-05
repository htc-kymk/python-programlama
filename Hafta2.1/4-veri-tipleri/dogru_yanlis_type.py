# ============================================================
# 4.4 Doğru / Yanlış ve 4.5 type()  (PDF Bölüm 4.4 - 4.5)
# bool'un yalnızca iki değeri var: True ve False (ışık anahtarı gibi).
# Bölüm 7'de karar verirken çok kullanacağız.
# ============================================================

print(10 > 3)     # 10, 3'ten büyük mü? -> True
print(2 > 7)      # 2, 7'den büyük mü?  -> False

# --- 4.5 type(): bir bilginin türünü sorar ---
print(type(28))       # <class 'int'>
print(type(1.65))     # <class 'float'>
print(type("Ayşe"))   # <class 'str'>
print(type("28"))     # <class 'str'>  <- DİKKAT: tırnak içinde olduğu için metin!
print(type(True))     # <class 'bool'>
