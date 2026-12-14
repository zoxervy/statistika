#!/usr/bin/env python3
"""Laporan versi pangkas (Bab I-V) dari Markdown vault -> docx + PDF.
Sumber teks: 02 Laporan/*.md. Gambar lampiran A/B diambil dari docx v6 (sumber aslinya tidak ada di repo).
Alur: susun Markdown -> pandoc -> LibreOffice (UNO) untuk gaya, daftar isi, nomor halaman, PDF.
Jalankan (butuh pandoc, soffice, python3 sistem dengan modul uno):
    .venv/bin/python Statistika-RegresiHarmonik/build/buat_docx_pangkas.py
Jangan dijalankan tanpa perintah (Aturan Kerja).
"""
import re, subprocess, sys, tempfile, time, zipfile
from pathlib import Path

VAULT = Path(__file__).resolve().parents[1]
LAP = VAULT / "02 Laporan"
BERKAS = LAP / "Berkas Laporan"
V6 = BERKAS / "Laporan_Curah_Hujan_Regresi_Harmonik_v6.docx"
OUT = BERKAS / "Laporan_Curah_Hujan_Regresi_Harmonik-pangkas.docx"
JUDUL = "Analisis Curah Hujan Bulanan Kota Mataram Tahun 2020–2025 dan Peramalan Tahun 2026 dengan Model Regresi Harmonik"
ANGGOTA = ["Ahmad Yusuf", "Gracia Yusti Euaggelion", "Raudhatul Athfal"]  # tanpa NIM (repo publik)
CITE = {"Astuti 2018": "Astuti dkk. (2018)", "Kusdarwati 2023": "Kusdarwati dkk. (2023)", "Anandari 2022": "Anandari dkk. (2022)",
        "Syendra Wanti 2026": "Syendra Wanti dkk. (2026)", "Susilokarti 2016": "Susilokarti dkk. (2016)", "Darmawan 2017": "Darmawan dkk. (2017)",
        "Tulak 2022": "Tulak dkk. (2022)", "Zega 2025": "Zega & Mardiningsih (2025)", "Habinuddin 2019": "Habinuddin dkk. (2019)",
        "Purnama 2021": "Purnama (2021)", "Kotarumalos 2025": "Kotarumalos dkk. (2025)", "Hadinata 2026": "Hadinata dkk. (2026)",
        "Aulia Putri 2026": "Aulia Putri dkk. (2026)", "Azmi 2020": "Azmi dkk. (2020)", "Permata 2024": "Permata dkk. (2024)"}
# urutan media docx v6 (dicek dari keterangan gambar): image3-8 = Lampiran A.1-A.6, image9-10 = Lampiran B.1-B.2
LAMP_A = [(2020, 2021, 78), (2021, 2022, 84), (2022, 2023, 79), (2023, 2024, 80), (2024, 2025, 73), (2025, 2026, 73)]
LAMP_B = ["Sheet Data: curah hujan bulanan 2020–2025 (tahun × bulan) beserta rata-rata tahunan dan bulanan",
          "Sheet Ringkasan: statistik deskriptif, statistik per tahun, rata-rata per bulan, dan grafik"]


def gambar_kerangka(path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    langkah = ["1. Data: 72 bulan curah hujan BPS (2020–2025)", "2. Statistik deskriptif dan pola hujan",
               "3. Sinus dan kosinus periode 12 bulan, taksir dengan OLS", "4. Uji F; R², Adjusted R², RMSE dan grafik",
               "5. Ramalan Januari–Desember 2026"]
    f, a = plt.subplots(figsize=(6.0, 5.2)); a.set_xlim(0, 1); a.set_ylim(-0.5, len(langkah) - 0.5); a.axis("off")
    for i, t in enumerate(langkah):
        y = len(langkah) - 1 - i
        a.add_patch(FancyBboxPatch((0.08, y - 0.3), 0.84, 0.6, boxstyle="round,pad=0.01", fc="white", ec="#1F2A36", lw=1.6))
        a.text(0.5, y, t, ha="center", va="center", fontsize=10.5, family="serif")
        if i: a.annotate("", xy=(0.5, y + 0.3), xytext=(0.5, y + 0.7), arrowprops=dict(arrowstyle="-|>", color="#1F2A36", lw=2, mutation_scale=18))
    f.tight_layout(); f.savefig(path, dpi=200); plt.close(f)


def bersih(md):
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)                      # frontmatter
    md = re.sub(r"^(Berikutnya|Sebelumnya|Terkait):.*$", "", md, flags=re.M)     # navigasi Obsidian
    md = re.sub(r"^---\s*$", "", md, flags=re.M)
    md = re.sub(r"^\*\*Paragraf \d.*$", "", md, flags=re.M)                   # label "Paragraf N (...)" di vault
    md = re.sub(r" \((?:\d+ paragraf, )?\[\[K\d\d[^]]*\]\]\)", "", md)          # catatan konsultasi di judul
    md = re.sub(r"!\[\[(gambar_4_[^]]+\.png)\]\]", lambda m: f"![]({VAULT / 'Berkas/bab4' / m.group(1)}){{width=14cm}}", md)
    md = re.sub(r"\[\[([^]|]+)\|([^]]+)\]\]", r"\2", md)
    md = re.sub(r"\[\[([^]]+)\]\]", lambda m: CITE.get(m.group(1), m.group(1)), md)
    # keterangan tabel/gambar: baris tebal "Tabel x"/"Gambar x" + baris sumber miring -> rata tengah
    md = re.sub(r"^\*\*((?:Tabel|Gambar) [\dA-C.]+ .*?)\*\*\s*$", r'::: {custom-style="Keterangan"}\n**\1**\n:::', md, flags=re.M)
    md = re.sub(r"^\*Sumber:? (.*?)\*\s*$", r'::: {custom-style="Sumber"}\n*Sumber: \1*\n:::', md, flags=re.M)
    md = re.sub(r"^(!\[\]\(.*)$", r'::: {custom-style="Gambar"}\n\1\n:::', md, flags=re.M)
    return lebar_tabel(md)


def lebar_tabel(md):
    """Baris pemisah pipe table dibuat panjang dan sebanding isi kolom, supaya pandoc memberi lebar penuh dan proporsional."""
    def ganti(m):
        baris = m.group(0).rstrip("\n").split("\n")
        sel = [[c.strip() for c in b.strip().strip("|").split("|")] for b in baris]
        n = len(sel[0]); lebar = [max(8, *(len(r[i].strip("*")) for r in sel if i < len(r) and r is not sel[1])) ** 0.5 for i in range(n)]  # akar: kolom pendek tetap terbaca
        skala = max(1.0, 110 / sum(lebar))
        pemisah = []
        for i, c in enumerate(sel[1]):
            d = "-" * max(3, int(lebar[i] * skala))
            pemisah.append((":" if c.startswith(":") else "") + d + (":" if c.endswith(":") else ""))
        baris[1] = "|" + "|".join(pemisah) + "|"
        return "\n".join(baris) + "\n"
    return re.sub(r"(?:^\|.*\n)+", ganti, md, flags=re.M)


def bab(nama):
    md = bersih((LAP / f"{nama}.md").read_text(encoding="utf-8"))
    return re.sub(r"^# Bab (\w+) (.*)$", lambda m: f"# BAB {m.group(1)} {m.group(2).upper()}", md, flags=re.M)


def susun(tmp):
    gambar_kerangka(tmp / "kerangka.png")
    with zipfile.ZipFile(V6) as z:
        for i in range(3, 11): (tmp / f"image{i}.png").write_bytes(z.read(f"word/media/image{i}.png"))
    logo = VAULT / "Berkas" / "logo_ubg.png"
    s = ['::: {custom-style="Sampul"}', f"**{JUDUL.upper()}**", "", f"![]({logo}){{width=5cm}}", "",
         "Dosen Pengampu:\\\nSiti Soraya, M.Si", "", "Disusun Oleh:\\\n" + "\\\n".join(ANGGOTA), "",
         "**PROGRAM STUDI S1 ILMU KOMPUTER\\\nFAKULTAS TEKNIK\\\nUNIVERSITAS BUMIGORA\\\n2026/2027**", ":::", ""]
    # Abstrak dan Kata Pengantar: buang judul catatan, label paragraf, dan keterangan internal
    ak = bersih((LAP / "Abstrak dan Kata Pengantar.md").read_text(encoding="utf-8"))
    ak = re.sub(r"^# .*$|^Halaman terpisah.*$", "", ak, flags=re.M)
    ak = re.sub(r"^(Mataram, .*?)\s*\n(\*\*Penulis.*\*\*)$", r'::: {custom-style="TTD"}\n\1\\\n\2\n:::', ak, flags=re.M).replace("## ABSTRAK", "# ABSTRAK").replace("## KATA PENGANTAR", "# KATA PENGANTAR")
    s += [ak, "", "# DAFTAR ISI", "", "[[DAFTAR_ISI]]", ""]
    s += [bab("Bab I Pendahuluan")]
    b2 = bab("Bab II Kajian Pustaka").replace("Semua subbab bersitasi.", "")
    t21 = bersih((VAULT / "03 Artikel" / "Tabel 2.1 Penelitian Terdahulu.md").read_text(encoding="utf-8"))
    tabel = "\n".join(l for l in t21.splitlines() if l.startswith("|"))
    b2 = b2.replace("\n## 2.7", '\n::: {custom-style="Keterangan"}\n**Tabel 2.1 Penelitian terdahulu**\n:::\n\n' + tabel + "\n\n## 2.7", 1)
    b2 = b2.rstrip() + f'\n\n::: {{custom-style="Gambar"}}\n![]({tmp / "kerangka.png"}){{width=11cm}}\n:::\n\n' \
         '::: {custom-style="Keterangan"}\n**Gambar 2.1 Kerangka pemikiran penelitian**\n:::\n\n' \
         '::: {custom-style="Sumber"}\n*Sumber: diadaptasi dari Kusdarwati dkk. (2023) dan Astuti dkk. (2018).*\n:::\n'
    s += [b2, bab("Bab III Metode Penelitian"), bab("Bab IV Hasil dan Pembahasan"), bab("Bab V Kesimpulan dan Saran")]
    dp = bersih((LAP / "Daftar Pustaka.md").read_text(encoding="utf-8"))
    dp = re.sub(r"^# .*$|^Catatan:.*$|^Format APA.*$", "", dp, flags=re.M)
    s += ["# DAFTAR PUSTAKA", "", '::: {custom-style="Pustaka"}', dp.strip(), ":::", ""]
    s += ["# LAMPIRAN", "", "## Lampiran A Tangkapan Tabel 1.2.1 BPS Kota Mataram", "",
          'Tangkapan kolom jumlah curah hujan pada Tabel 1.2.1 tiap edisi. Baris Januari sampai Desember adalah data tahun yang dipakai; baris "Kota Mataram" adalah rata-rata 12 bulan.', ""]
    for i, (th, ed, hal) in enumerate(LAMP_A, 1):
        s += [f'::: {{custom-style="Gambar"}}\n![]({tmp / f"image{i + 2}.png"}){{width=14cm}}\n:::',
              f'::: {{custom-style="Keterangan"}}\n**Gambar A.{i} Tabel 1.2.1 Kota Mataram dalam Angka {ed} (data {th}, halaman PDF {hal})**\n:::', ""]
    s += ["## Lampiran B Tangkapan Lembar Kerja Excel", "",
          "Tangkapan lembar kerja *Data_Curah_Hujan_Mataram_Bab3.xlsx*. Sel biru adalah angka dari publikasi BPS; sel lain berupa rumus Excel (AVERAGE, MEDIAN, MODE, STDEV, MIN, MAX, COUNT).", ""]
    for i, t in enumerate(LAMP_B, 1):
        s += [f'::: {{custom-style="Gambar"}}\n![]({tmp / f"image{i + 8}.png"}){{width=14cm}}\n:::',
              f'::: {{custom-style="Keterangan"}}\n**Gambar B.{i} {t}**\n:::', ""]
    lc = (LAP / "Lampiran.md").read_text(encoding="utf-8").split("## Lampiran C. ", 1)[1]
    s += ["## Lampiran C " + bersih(lc)]
    return "\n".join(s)


UNO = r'''
import sys, time, uno
from com.sun.star.beans import PropertyValue
from com.sun.star.style.ParagraphAdjust import CENTER, BLOCK, LEFT
from com.sun.star.style.BreakType import PAGE_BEFORE
def pv(n, v): p = PropertyValue(); p.Name, p.Value = n, v; return p
src, out = sys.argv[1], sys.argv[2]
ctx = uno.getComponentContext()
res = ctx.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", ctx)
for _ in range(60):
    try: c = res.resolve("uno:socket,host=localhost,port=2083;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(1)
desk = c.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", c)
d = desk.loadComponentFromURL(uno.systemPathToFileUrl(src), "_blank", 0, (pv("Hidden", True),))
ps = d.StyleFamilies.getByName("ParagraphStyles")
def gaya(nama, **kw):
    if not ps.hasByName(nama): return
    s = ps.getByName(nama)
    for k, v in kw.items(): setattr(s, k, v)
ls15 = uno.createUnoStruct("com.sun.star.style.LineSpacing"); ls15.Mode, ls15.Height = 0, 150
ls10 = uno.createUnoStruct("com.sun.star.style.LineSpacing"); ls10.Mode, ls10.Height = 0, 100
for n in ("Standard", "Default Paragraph Style", "Text Body", "Body Text", "First Paragraph", "Compact", "Heading 1", "Heading 2", "Heading 3",
          "Keterangan", "Sumber", "Gambar", "Sampul", "TTD", "Pustaka", "Table Contents", "Contents 1", "Contents 2", "Contents 3", "Contents Heading"):
    gaya(n, CharFontName="Times New Roman", CharHeight=12.0, CharColor=0)
for n in ("Text Body", "Body Text", "First Paragraph"):
    gaya(n, ParaLineSpacing=ls15, ParaAdjust=BLOCK, ParaFirstLineIndent=1250, ParaTopMargin=0, ParaBottomMargin=200)
gaya("Compact", ParaLineSpacing=ls15, ParaAdjust=BLOCK, ParaBottomMargin=0)
gaya("Heading 1", ParaAdjust=CENTER, CharWeight=150.0, CharHeight=14.0, BreakType=PAGE_BEFORE, ParaTopMargin=0, ParaBottomMargin=500)
for n in ("Heading 2", "Heading 3"): gaya(n, ParaAdjust=LEFT, CharWeight=150.0, CharPosture=uno.Enum("com.sun.star.awt.FontSlant", "NONE"), ParaTopMargin=300, ParaBottomMargin=150, ParaKeepTogether=True)
for n in ("Keterangan", "Gambar", "Sampul"): gaya(n, ParaAdjust=CENTER, ParaFirstLineIndent=0)
gaya("Gambar", ParaKeepTogether=True)  # gambar tidak terpisah dari keterangannya
gaya("TTD", ParaAdjust=uno.Enum("com.sun.star.style.ParagraphAdjust", "RIGHT"), ParaFirstLineIndent=0, ParaTopMargin=400)
gaya("Keterangan", ParaTopMargin=150, ParaBottomMargin=100)
gaya("Sumber", ParaAdjust=CENTER, ParaFirstLineIndent=0, CharHeight=10.0, ParaBottomMargin=300)
gaya("Sampul", ParaLineSpacing=ls15, ParaBottomMargin=500, CharHeight=13.0)
gaya("Pustaka", ParaAdjust=LEFT, ParaLeftMargin=1250, ParaFirstLineIndent=-1250, ParaLineSpacing=ls10, ParaBottomMargin=250)
gaya("Table Contents", ParaLineSpacing=ls10, ParaFirstLineIndent=0, CharHeight=10.0)
# Isi tabel: 10 pt, spasi tunggal, tanpa inden
tabs = d.TextTables
for i in range(tabs.Count):
    t = tabs.getByIndex(i)
    for nama in t.CellNames:
        sel = t.getCellByName(nama); sel.LeftBorderDistance = sel.RightBorderDistance = 60  # 0,6 mm
        en = sel.Text.createEnumeration()
        while en.hasMoreElements():
            p = en.nextElement()
            p.CharFontName = "Times New Roman"
            p.CharHeight, p.ParaLineSpacing, p.ParaFirstLineIndent, p.ParaTopMargin, p.ParaBottomMargin = (10.0 if t.Columns.Count <= 8 else 8.0), ls10, 0, 0, 0
# Keterangan tabel tetap bersama tabelnya (keterangan gambar ada di bawah gambar, jadi tidak perlu)
en = d.Text.createEnumeration()
while en.hasMoreElements():
    p = en.nextElement()
    if p.supportsService("com.sun.star.text.Paragraph") and p.ParaStyleName == "Keterangan" and p.String.startswith("Tabel"):
        p.ParaKeepTogether = True
# Halaman: A4, margin kiri 4 cm, lainnya 3 cm, nomor halaman tengah bawah
pg = d.StyleFamilies.getByName("PageStyles")
for nama in pg.ElementNames:
    s = pg.getByName(nama)
    s.Width, s.Height, s.LeftMargin, s.RightMargin, s.TopMargin, s.BottomMargin = 21000, 29700, 4000, 3000, 3000, 3000
st = pg.getByName("Standard") if pg.hasByName("Standard") else pg.getByName("Default Page Style")
st.FooterIsOn = True
ft = st.FooterText; ft.String = ""
f = d.createInstance("com.sun.star.text.TextField.PageNumber"); f.NumberingType = 4; f.SubType = uno.Enum("com.sun.star.text.PageNumberType", "CURRENT")
cur = ft.createTextCursor(); cur.ParaAdjust = CENTER; ft.insertTextContent(cur, f, False)
# Sampul tanpa nomor halaman
pg.getByName("First Page").FooterIsOn = False
first = d.Text.createEnumeration().nextElement(); first.PageDescName = "First Page"
# Daftar isi di penanda [[DAFTAR_ISI]]
sr = d.createSearchDescriptor(); sr.SearchString = "[[DAFTAR_ISI]]"
hit = d.findFirst(sr)
idx = d.createInstance("com.sun.star.text.ContentIndex"); idx.Title = ""; idx.Level = 2; idx.CreateFromOutline = True
hit.String = ""; hit.Text.insertTextContent(hit, idx, False)
# Heading DAFTAR ISI jangan masuk daftar isi: cukup biarkan (lazim di laporan)
d.getDocumentIndexes().getByIndex(0).update()
d.storeToURL(uno.systemPathToFileUrl(out), (pv("FilterName", "MS Word 2007 XML"),))
d.getDocumentIndexes().getByIndex(0).update()
d.storeToURL(uno.systemPathToFileUrl(out[:-5] + ".pdf"), (pv("FilterName", "writer_pdf_Export"),))
d.close(True)
try: desk.terminate()
except Exception: pass
'''


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        (tmp / "laporan.md").write_text(susun(tmp), encoding="utf-8")
        subprocess.run(["pandoc", str(tmp / "laporan.md"), "-f", "markdown+tex_math_dollars", "-o", str(tmp / "mentah.docx")], check=True)
        (tmp / "lo_gaya.py").write_text(UNO, encoding="utf-8")
        prof = (tmp / "lo").as_uri()
        lo = subprocess.Popen(["soffice", "--headless", "--invisible", "--nologo", "--norestore", f"-env:UserInstallation={prof}",
                               "--accept=socket,host=localhost,port=2083;urp;"])
        try:
            subprocess.run(["/usr/bin/python3", str(tmp / "lo_gaya.py"), str(tmp / "mentah.docx"), str(OUT)], check=True, timeout=300)
        finally:
            lo.terminate(); lo.wait(30)
    print("tersimpan:", OUT, OUT.with_suffix(".pdf"))


if __name__ == "__main__":
    main()
