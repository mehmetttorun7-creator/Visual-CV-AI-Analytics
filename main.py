import subprocess
import os
import sys
import io

# Windows Türkçe karakter düzeltmesi
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stdin  = io.TextIOWrapper(sys.stdin.buffer,  encoding='utf-8', errors='replace')

# ─────────────────────────────────────────────
def latex_kacis(metin):
    if not metin: return ""
    replacements = [
        ("&",  r"\&"),  ("%",  r"\%"),  ("$",  r"\$"),
        ("#",  r"\#"),  ("_",  r"\_"),  ("{",  r"\{"),
        ("}",  r"\}"),  ("~",  r"\textasciitilde{}"),
        ("^",  r"\textasciicircum{}"),
    ]
    for old, new in replacements:
        metin = metin.replace(old, new)
    return metin

# ─────────────────────────────────────────────
def bilgi_topla():
    print("\n" + "="*60)
    print("      ✨ MODERN & ŞIK CV OLUŞTURUCU ✨")
    print("="*60)

    v = {}
    
    # 1. KİŞİSEL
    print("\n[1/7] TEMEL BİLGİLER")
    v["ad"]       = input("   Ad Soyad        : ").strip() or "İsim Soyisim"
    v["pozisyon"] = input("   Ünvan           : ").strip() or "Yazılım Mühendisi"
    v["sehir"]    = input("   Şehir           : ").strip() or "Ankara"
    v["telefon"]  = input("   Telefon         : ").strip() or "05XX XXX XX XX"
    v["eposta"]   = input("   E-posta         : ").strip() or "ornek@mail.com"
    v["linkedin"] = input("   LinkedIn        : ").strip()
    v["github"]   = input("   GitHub          : ").strip()

    # 2. ÖZET
    print("\n[2/7] KISA ÖZET (Kendinizi 1-2 cümleyle tanıtın)")
    v["ozet"] = input("   > ").strip() or "Profesyonel kariyerine odaklanmış, öğrenmeye açık biriyim."

    # 3. EĞİTİM
    print("\n[3/7] EĞİTİM BİLGİSİ (Bitirmek için boş bırakın)")
    egitimler = []
    while True:
        okul = input("\n   Okul Adı        : ").strip()
        if not okul: break
        bolum  = input("   Bölüm           : ").strip()
        yillar = input("   Yıllar (Örn: 2020-2024): ").strip()
        gpa    = input("   Not Ortalaması  : ").strip()
        egitimler.append((okul, bolum, yillar, gpa))
    v["egitimler"] = egitimler

    # 4. DENEYİM / PROJELER
    print("\n[4/7] DENEYİM & PROJELER (Bitirmek için boş bırakın)")
    deneyimler = []
    while True:
        bas = input("\n   Şirket/Proje Adı: ").strip()
        if not bas: break
        rol   = input("   Pozisyon/Rol    : ").strip()
        tarih = input("   Tarih Aralığı   : ").strip()
        print("   Açıklama maddeleri (bitirmek için boş bırakın):")
        maddeler = []
        while True:
            m = input("     • ").strip()
            if not m: break
            maddeler.append(m)
        deneyimler.append((bas, rol, tarih, maddeler))
    v["deneyimler"] = deneyimler

    # 5. SERTİFİKALAR
    print("\n[5/7] SERTİFİKALAR (Bitirmek için boş bırakın)")
    sertifikalar = []
    while True:
        sertifika = input("\n   Sertifika Adı  : ").strip()
        if not sertifika: break
        kurum = input("   Kurum/Yıl       : ").strip()
        sertifikalar.append((sertifika, kurum))
    v["sertifikalar"] = sertifikalar

    # 6. BECERİLER
    print("\n[6/7] BECERİLER (Virgülle ayırın, örn: Python, Java, SQL)")
    v["beceriler"] = input("   Beceriler: ").strip()

    # 7. DİLLER & HOBİLER
    print("\n[7/7] EK BİLGİLER")
    v["diller"]  = input("   Diller (örn: İngilizce, Almanca): ").strip()
    v["hobiler"] = input("   Hobiler (örn: Satranç, Müzik): ").strip()

    return v

# ─────────────────────────────────────────────
def latex_olustur(v):
    ad = v["ad"]
    isim  = ad.split()[0] if ad.split() else ad
    soyad = " ".join(ad.split()[1:]) if len(ad.split()) > 1 else ""

    # Eğitim
    egitim_blok = ""
    for okul, bolum, yillar, gpa in v["egitimler"]:
        not_str = f"Not Ort: {latex_kacis(gpa)}" if gpa else ""
        egitim_blok += f"\\cventry{{{latex_kacis(yillar)}}}{{{latex_kacis(bolum)}}}{{{latex_kacis(okul)}}}{{}}{{}}{{{not_str}}}\n"

    # Deneyim
    deneyim_blok = ""
    for bas, rol, tarih, maddeler in v["deneyimler"]:
        item_str = ""
        if maddeler:
            item_str = "\\begin{itemize}\n" + "\n".join([f"\\item {latex_kacis(m)}" for m in maddeler]) + "\n\\end{itemize}"
        deneyim_blok += f"\\cventry{{{latex_kacis(tarih)}}}{{{latex_kacis(rol)}}}{{{latex_kacis(bas)}}}{{}}{{}}{{{item_str}}}\n\n"

    # Sertifikalar
    sertifika_blok = ""
    if v["sertifikalar"]:
        sertifika_blok = "\\section{Sertifikalar}\n"
        for s, k in v["sertifikalar"]:
            sertifika_blok += f"\\cvitem{{{latex_kacis(k)}}}{{{latex_kacis(s)}}}\n"

    sosyal = ""
    if v.get("linkedin"): sosyal += f"\\social[linkedin]{{{v['linkedin']}}}\n"
    if v.get("github"):   sosyal += f"\\social[github]{{{v['github']}}}\n"

    tex = rf"""
\documentclass[11pt,a4paper,sans]{{moderncv}}
\moderncvstyle{{banking}}
\moderncvcolor{{blue}}
\nopagenumbers{{}}

\usepackage[utf8]{{inputenc}}
\usepackage[T1]{{fontenc}}
\usepackage[turkish]{{babel}}
\usepackage[scale=0.82]{{geometry}}

%--- Bilgiler ---
\name{{{latex_kacis(isim)}}}{{{latex_kacis(soyad)}}}
\title{{{latex_kacis(v['pozisyon'])}}}
\address{{{latex_kacis(v['sehir'])}}}{{}}{{}}
\phone[mobile]{{{latex_kacis(v['telefon'])}}}
\email{{{latex_kacis(v['eposta'])}}}
{sosyal}

\begin{{document}}
\makecvtitle

\section{{Özet}}
{{\small {latex_kacis(v['ozet'])}}}

\section{{Eğitim}}
{egitim_blok}

\section{{Deneyim \& Projeler}}
{deneyim_blok}

{sertifika_blok}

\section{{Beceriler \& Yetkinlikler}}
\cvitem{{}}{{{latex_kacis(v['beceriler'])}}}

\section{{Dil Bilgisi}}
\cvitem{{}}{{{latex_kacis(v['diller'])}}}

\section{{İlgi Alanları \& Hobiler}}
\cvitem{{}}{{{latex_kacis(v['hobiler'])}}}

\end{{document}}
"""
    return tex

# ─────────────────────────────────────────────
if __name__ == "__main__":
    klasor = os.path.dirname(os.path.abspath(__file__))
    veri = bilgi_topla()
    tex_icerik = latex_olustur(veri)
    
    tex_dosya = os.path.join(klasor, "ozgecmis.tex")
    pdf_dosya = os.path.join(klasor, "ozgecmis.pdf")

    with open(tex_dosya, "w", encoding="utf-8") as f:
        f.write(tex_icerik)

    print("\n📄 PDF oluşturuluyor... (Lütfen bekleyin)")
    result = subprocess.run(["pdflatex", "-interaction=nonstopmode", "ozgecmis.tex"], cwd=klasor, capture_output=True)
    
    if os.path.exists(pdf_dosya):
        print(f"\n✅ Başarılı! {pdf_dosya} dosyası güncellendi.")
        # PDF'i açmayı dene
        try:
            os.startfile(pdf_dosya)
        except:
            print("Not: PDF dosyası otomatik açılamadı ama başarıyla oluşturuldu.")
    else:
        print("\n❌ PDF oluşturma hatası!")
        print("İpucu: Bilgisayarınızda MiKTeX veya TeX Live yüklü ve 'pdflatex' komutu terminalde çalışıyor olmalıdır.")
        print("-" * 30)
        print("Hata Detayı:")
        print(result.stdout.decode('utf-8', errors='ignore'))
        print(result.stderr.decode('utf-8', errors='ignore'))
