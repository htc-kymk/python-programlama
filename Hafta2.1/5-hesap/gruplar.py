# ============================================================
# 5.1 Hesap işaretleri: DIV ve MOD  (PDF Bölüm 5.1)
#   +  -  *  /     toplama, çıkarma, çarpma (x değil *), bölme
#   //  tam bölme (föyde DIV): kaç tam grup?
#   %   kalan     (föyde MOD): kaç tane arttı?
#   17 // 5 = 3      17 % 5 = 2      17 / 5 = 3.4
# ============================================================

kalem = 17
grup = kalem // 5      # tam grup sayısı
artan = kalem % 5      # artan kalem

print(f"{grup} tam grup, {artan} kalem artar.")

# Beklenen: 3 tam grup, 2 kalem artar.
# NOT: Tek mi çift mi? sayi % 2 sonucu 0 ise çift.
