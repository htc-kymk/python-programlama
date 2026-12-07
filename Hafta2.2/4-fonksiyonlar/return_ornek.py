# ============================================================
# 4.3 return: fonksiyondan sonuç almak  (PDF Bölüm 4.3)
# print  -> değeri EKRANA yazar. Sonucu başka hesapta kullanamayız.
# return -> değeri çağrıldığı yere GERİ GÖNDERİR. x = fonksiyon(...) ile kutuya konabilir.
# return satırında fonksiyon biter; altındaki satırlar çalışmaz.
# len(liste) de böyle çalışır: ekrana yazmaz, bir sayı döndürür.
# ============================================================

def kdv_ekle(fiyat):
    return fiyat * 1.20

toplam = kdv_ekle(100) + kdv_ekle(50)    # 120.0 + 60.0
print(f"KDV dahil toplam: {toplam} TL")  # 180.0

