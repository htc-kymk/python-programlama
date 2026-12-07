# ============================================================
# 1.1 Sınıf alıştırması: Sonsuz döngü  (PDF Bölüm 1.1)
# Soru: Bu döngü neden hiç bitmiyor? Nasıl düzeltilir?
# ============================================================

# HATALI HALİ (çalıştırmak için başındaki # işaretlerini kaldırın, Ctrl+C ile durdurun):
# i = 1
# while i <= 5:
#     print(i)
#
# Neden? i hep 1 kalıyor. 1 <= 5 hep doğru, koşul hiç yanlış olmuyor.

# DÜZELTİLMİŞ HALİ: döngünün içinde i değişmeli
i = 1
while i <= 5:
    print(i)
    i = i + 1      # eksik olan satır

# Kural: while koşulundaki değişken, döngünün İÇİNDE değişmeli.
