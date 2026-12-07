# ============================================================
# 4. Fonksiyonlar: kendi komutlarımızı yazmak  (PDF Bölüm 4 - 4.2)
# İki gündür fonksiyon KULLANIYORUZ: print(), input(), len(), range(), int()
# Şimdi kendimiz YAZIYORUZ. Benzetme: yemek tarifi. Bir kez yaz, istediğin kadar "yap" de.
# Neden? Tekrar etmemek, okunaklı kod, hatayı tek yerde düzeltmek.
# ============================================================

# --- 4.1 def: tanımla ve çağır ---
def selamla():                       # def = define (tanımla). Sonda : var, if gibi
    print("Merhaba!")                # fonksiyona ait satırlar 4 boşluk içeride
    print("Atölyeye hoş geldin.")

selamla()      # fonksiyonu çağır
selamla()      # bir daha çağır

# DİKKAT: Tanımlamak çalıştırmak DEĞİLDİR. Tarifi deftere yazmak yemeği pişirmez.
# selamla() satırlarını silerseniz ekrana hiçbir şey yazmaz.
# DİKKAT: Fonksiyon, çağrıldığı satırdan ÖNCE tanımlanmalı (yoksa NameError).
print("*" * 30 + "\n")


# --- 4.2 Parametre: fonksiyona bilgi vermek ---
# Parantezdeki isim bir kutudur; çağırırken verdiğimiz değer bu kutuya konur.
def selamla_isimle(isim):
    print(f"Merhaba {isim}!")

selamla_isimle("Ayşe")       # isim kutusuna "Ayşe" konur
selamla_isimle("Can")        # bu sefer "Can" konur
# NOT: PDF'te ikisinin de adı selamla. Aynı dosyada olduğu için burada ikincisine
# selamla_isimle dedik; aynı adla ikinci def yazılırsa ilki silinir.
print("*" * 30 + "\n")

# --- Birden fazla parametre: dünkü kutular problemi, kutu boyu da değişebilir ---
def kutu_hesapla(urun, kutu_boyu):
    dolu = urun // kutu_boyu
    artan = urun % kutu_boyu
    print(f"{urun} ürün: {dolu} dolu kutu, {artan} ürün artar")

kutu_hesapla(25, 12)         # urun = 25, kutu_boyu = 12 (SIRAYLA yerleşir)
kutu_hesapla(30, 6)
# kutu_hesapla(12, 25) yazsaydık? -> 12 ürün: 0 dolu kutu, 12 artar
