# ============================================================
# 3.1 - 3.4 Önce tahmin edin, sonra çalıştırın  (PDF mor kutular)
# ============================================================

# --- Liste (Bölüm 3.1) ---
meyveler = ["elma", "armut", "kiraz", "muz"]
print(meyveler[1])          # armut  (0'dan saydığımız için 1 = ikinci eleman)
print(meyveler[-1])         # muz
print(len(meyveler))        # 4
print("muz" in meyveler)    # True
# print(meyveler[4])        # IndexError: son indeks 3. Göstermek için # kaldırın.
print("*" * 30)

# --- Sözlük (Bölüm 3.4) ---
stok = {"elma": 10, "armut": 0}
stok["elma"] = stok["elma"] - 3
print(stok["elma"])         # 7
print("kiraz" in stok)      # False
print(len(stok))            # 2  (anahtar sayısı)
print("*" * 30)

# --- Demet ve küme (Bölüm 3.4) ---
t = (1, 2, 3)
k = {1, 2, 2, 3, 3, 3}
print(len(t), len(k))       # 3 3  (küme tekrarları atar: {1, 2, 3})
