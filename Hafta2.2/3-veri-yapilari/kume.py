# ============================================================
# 3.3 Küme (set)  (PDF Bölüm 3.3)
# Süslü parantez { }. AYNI DEĞERİ İKİ KEZ TUTMAZ ve SIRASI YOKTUR (indeks yok).
# En sık kullanımı: bir listedeki tekrarları atmak.
# ============================================================

# 1) Doğrudan { } ile yazmak
renkler = {"kırmızı", "mavi", "kırmızı", "yeşil"}
print(len(renkler))                 # 3: tekrar eden "kırmızı" bir kez sayılır
# 4 eleman yazdık, neden 3?

# 2) Bir listeden set() ile yapmak
ziyaretler = ["Ankara", "İzmir", "Ankara", "Bursa", "İzmir", "Ankara"]

sehirler = set(ziyaretler)          # tekrarları at
print(len(ziyaretler), "ziyaret")   # 6
print(len(sehirler), "farklı şehir")  # 3

sehirler.add("Antalya")             # listede append, kümede add
print("Bursa" in sehirler)          # True
print(sorted(sehirler))             # alfabetik sıralı LİSTE olarak

# NOT: print(sehirler) yazılırsa sıra her çalıştırmada farklı olabilir. Sıralı görmek için sorted().
# sehirler[0] yazarsak? -> TypeError, kümede indeks yok.

# DİKKAT: Boş küme için set() yazılır. {} boş bir SÖZLÜK oluşturur:
bos = {}
print(type(bos))                    # <class 'dict'>
bos_kume = set()
print(type(bos_kume))               # <class 'set'>
