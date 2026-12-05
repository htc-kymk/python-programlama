# ============================================================
# 7.5 Girinti: hangi satır if'e ait?  (PDF Bölüm 7.5)
# Anlatırken: Python bir satırın if'e ait olup olmadığını
# satır başındaki boşluktan anlar.
# ============================================================

yas = 20

if yas >= 18:
    print("Oy kullanabilirsiniz.")      # if'e ait: yalnızca koşul doğruysa
    print("Sandığa gidebilirsiniz.")    # if'e ait
print("İyi günler!")                    # if'e ait değil: her zaman çalışır

# Deneyin: yas = 15 yapın. Yalnızca "İyi günler!" yazar.
