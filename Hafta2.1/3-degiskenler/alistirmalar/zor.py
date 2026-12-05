# ============================================================
# Değişkenler: ZOR alıştırmalar  (PDF Bölüm 3.3, alıştırma 3-4)
# ============================================================

# --- 3. Kutuları değiştir ---
# İki bardağın içindekini değiştirmek için üçüncü boş bardak gerekir.
a = "çay"
b = "kahve"
gecici = a           # çayı boş bardağa koy|
a = b                # kahveyi a'ya koy
b = gecici           # boş bardaktaki çayı b'ye koy
print("a:", a)       # kahve
print("b:", b)       # çay
# Gecici olmadan a = b; b = a yazarsak? -> ikisi de kahve olur.
print("*" * 30 + "\n")

# --- 4. Üç kutuyu döndür: sonunda a = 2, b = 3, c = 1 ---
a = 1
b = 2
c = 3
gecici = a           # 1'i kenara koy
a = b                # a = 2
b = c                # b = 3
c = gecici           # c = 1
print(a, b, c)       # 2 3 1
