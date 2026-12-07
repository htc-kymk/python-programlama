# ============================================================
# 3.4 Sözlük (dict)  (PDF Bölüm 3.4)
# Her değerin bir ANAHTARI var. Telefon rehberi: isme bak, numarayı bul.
# { anahtar: değer, ... }  Değere sıra numarasıyla değil, anahtarla ulaşılır.
# ============================================================

rehber = {"Ayşe": "0532 111 22 33", "Can": "0544 555 66 77"}

print(rehber["Ayşe"])               # anahtarla değere ulaş
rehber["Zeynep"] = "0505 999 88 77"  # yeni kayıt ekle (anahtar yoksa eklenir)
rehber["Can"] = "0555 000 11 22"     # var olanı değiştir (anahtar varsa güncellenir)
print(len(rehber), "kişi")          # 3
print("Mehmet" in rehber)           # bu anahtar var mı? -> False

for isim, numara in rehber.items():  # .items() -> (anahtar, değer) çiftleri
    print(f"{isim}: {numara}")

# DİKKAT: rehber["Mehmet"] -> KeyError. Önce if "Mehmet" in rehber: ile kontrol edin.
print("*" * 30 + "\n")

# --- İnternetten gelen bilgi de çoğunlukla sözlüktür (3. hafta hava durumu widget'ı!) ---
hava = {"sehir": "Ankara", "sicaklik": 12, "durum": "bulutlu"}

print(f"{hava['sehir']}: {hava['sicaklik']} derece, {hava['durum']}")
# NOT: f-string çift tırnaklı, bu yüzden içeride anahtarlar TEK tırnakla yazıldı.
