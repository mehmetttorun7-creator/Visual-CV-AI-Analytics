# 📄 Modern LaTeX CV Oluşturucu

Bu proje, kullanıcıdan terminal üzerinden aldığı bilgileri kullanarak şık ve profesyonel bir **moderncv** tarzında özgeçmiş (CV) oluşturur.

## 🚀 Özellikler
- **İnteraktif Giriş:** Kullanıcıdan eğitim, deneyim, projeler ve beceriler gibi bilgileri adım adım alır.
- **Otomatik LaTeX Üretimi:** Girilen bilgileri `moderncv` (banking stili) şablonuna dönüştürür.
- **PDF Çıktısı:** `pdflatex` kullanarak anında PDF oluşturur.
- **Türkçe Karakter Desteği:** UTF-8 kodlaması ve `turkish babel` paketi ile kusursuz Türkçe desteği sunar.

## 🛠️ Kurulum ve Gereksinimler

1. **Python:** Bilgisayarınızda Python 3.x yüklü olmalıdır.
2. **LaTeX Dağıtımı:** PDF oluşturmak için [MiKTeX](https://miktex.org/) veya [TeX Live](https://www.tug.org/texlive/) yüklü olmalı ve `pdflatex` komutu terminalden erişilebilir olmalıdır.

## 💻 Kullanım

1. Terminali açın ve proje klasörüne gidin.
2. Programı çalıştırın:
   ```bash
   python main.py
   ```
3. Terminaldeki yönergeleri takip ederek bilgilerinizi girin.
4. Program bittiğinde aynı klasörde `ozgecmis.pdf` dosyası oluşacaktır.

## 📂 Dosya Yapısı
- `main.py`: Ana program ve LaTeX şablonu.
- `.gitignore`: Gereksiz dosyaların repoya girmesini engeller.
- `README.md`: Proje açıklaması.

---
*Not: Bu proje bir ödev/çalışma kapsamında hazırlanmıştır.*
