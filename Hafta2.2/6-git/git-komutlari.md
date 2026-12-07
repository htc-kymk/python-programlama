<!--
6. Git ve GitHub  (PDF Bölüm 6)
Bu bölümde Python kodu yok; komutlar terminale yazılır.
DİKKAT: Kurs bilgisayarlarında git config yapmayın, GitHub'a giriş yapmayın. Evde uygulanır.
-->

# Git Komutları (PDF Bölüm 6)

## 6.2 Kendini tanıt (bilgisayar başına bir kez, yalnızca KENDİ bilgisayarında)

    git config --global user.name "Adınız Soyadınız"
    git config --global user.email "github-epostaniz@ornek.com"

## 6.3 Repoyu indir (clone)

    cd Documents
    git clone https://github.com/KULLANICI_ADINIZ/python-atolyesi.git
    cd python-atolyesi

## 6.4 Durum → hazırlık → kayıt → geçmiş

    git status                     # kararsız kalınca ilk bu
    git add while_ornek.py         # tek dosya
    git add .                      # tüm değişiklikler
    git commit -m "while döngüsü örneği eklendi"
    git log --oneline

## 6.5 Değişiklik yapıp tekrar kaydet

    git status                     # video_suresi.py "modified"
    git diff                       # - kırmızı silinen, + yeşil eklenen
    git add video_suresi.py
    git commit -m "Video süresi: geçersiz girdide tekrar soruyor"

## 6.6 GitHub'a gönder

    git push                       # VS Code: Sync Changes

## Her seferinde aynı döngü

    git status  →  git add .  →  git commit -m "..."  →  git push

## Sınıf alıştırması cevapları

1. Sıralama: dosyayı değiştir → `git add` → `git commit` → `git push`
2. Kararsız kalınca: `git status`
3. İyi mesaj: "Otopark ücretindeki 250 TL sınırı düzeltildi" (ne yapıldığını söylüyor)
4. `add` yapmadan `commit`: "nothing added to commit" der, kayıt oluşmaz
5. Push yapılmadıysa: Hayır, kayıt yalnızca bilgisayarda

Eşleştirme: 1-c, 2-e, 3-d, 4-b, 5-a

## Sık hatalar

- `fatal: not a git repository` → yanlış klasör. VS Code'da File → Open Folder ile repo klasörünü açın.
- `rejected` (git push) → GitHub'da sizde olmayan değişiklik var. Önce `git pull`, sonra `git push`.
