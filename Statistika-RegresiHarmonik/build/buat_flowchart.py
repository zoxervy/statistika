"""Flowchart metodologi poster (SVG) dalam dua tata letak: vertikal dan ringkas 2 kolom.
Pemakaian: python buat_flowchart.py FOLDER_KELUARAN
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape as e

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
BIRU, BIRU_MUDA, MERAH, MERAH_MUDA, TEKS, PANAH = "#0B4EA2", "#EAF1FB", "#C2185B", "#FCE4EC", "#1B2430", "#37474F"
FONT = "font-family=\"Arial, 'DejaVu Sans', Helvetica, sans-serif\""

TAHAP = [
    ("1. Studi Literatur", ["15 penelitian terdahulu", "regresi harmonik/Fourier"]),
    ("2. Pengumpulan Data", ["72 data curah hujan bulanan", "2020–2025, BPS Kota Mataram", "(asal BMKG)"]),
    ("3. Identifikasi Pola", ["Statistik deskriptif dan", "plot deret waktu", "(pola musiman 12 bulan)"]),
    ("4. Penetapan Orde Harmonik", ["k = 1: satu periode ulang", "sin(2πt/12), cos(2πt/12)"]),
    ("5. Estimasi OLS", ["Menaksir koefisien", "b₀, b₁, b₂"]),
    ("6. Evaluasi Model", ["R², RMSE, plot data", "terhadap nilai duga"]),
    ("7. Peramalan 2026", ["12 ramalan curah hujan", "bulanan (t = 72 – 83)"]),
    ("8. Kesimpulan", ["Amplitudo, fase,", "dan pola musim 2026"]),
]

def kotak(x, y, w, h, judul, baris):
    band = 38
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{BIRU_MUDA}" stroke="{BIRU}" stroke-width="2.5"/>',
         f'<path d="M{x},{y+12} a12,12 0 0 1 12,-12 h{w-24} a12,12 0 0 1 12,12 v{band-12} h{-w} z" fill="{BIRU}"/>',
         f'<text x="{x+w/2}" y="{y+band/2+7}" text-anchor="middle" font-size="19" font-weight="bold" fill="#fff" {FONT}>{e(judul)}</text>']
    tinggi = len(baris) * 22; y0 = y + band + (h - band - tinggi) / 2 + 16
    for i, b in enumerate(baris):
        s.append(f'<text x="{x+w/2}" y="{y0+i*22}" text-anchor="middle" font-size="16.5" fill="{TEKS}" {FONT}>{e(b)}</text>')
    return "\n".join(s)

def oval(cx, cy, w, h, teks):
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{h/2}" fill="{BIRU}"/>'
            f'<text x="{cx}" y="{cy+7}" text-anchor="middle" font-size="19" font-weight="bold" fill="#fff" {FONT}>{e(teks)}</text>')

def belah(cx, cy, hw, hh):
    pts = f"{cx},{cy-hh} {cx+hw},{cy} {cx},{cy+hh} {cx-hw},{cy}"
    t = [("Uji F", 20, "bold", MERAH), ("Pola musiman nyata?", 15.5, "normal", TEKS), ("H₀: b₁ = b₂ = 0", 15, "normal", TEKS)]
    s = [f'<polygon points="{pts}" fill="{MERAH_MUDA}" stroke="{MERAH}" stroke-width="2.5"/>']
    for i, (tx, sz, bw, col) in enumerate(t):
        s.append(f'<text x="{cx}" y="{cy-16+i*22}" text-anchor="middle" font-size="{sz}" font-weight="{bw}" fill="{col}" {FONT}>{e(tx)}</text>')
    return "\n".join(s)

def buntu(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="2" stroke-dasharray="7 5"/>'
            f'<text x="{x+w/2}" y="{y+h/2-3}" text-anchor="middle" font-size="15.5" fill="#4B5563" {FONT}>Model musiman</text>'
            f'<text x="{x+w/2}" y="{y+h/2+18}" text-anchor="middle" font-size="15.5" fill="#4B5563" {FONT}>tidak dipakai</text>')

def panah(pts, label=None, lpos=None):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    s = f'<path d="{d}" fill="none" stroke="{PANAH}" stroke-width="3" marker-end="url(#ujung)"/>'
    if label:
        lx, ly = lpos
        s += f'<text x="{lx}" y="{ly}" text-anchor="middle" font-size="17" font-weight="bold" fill="{MERAH}" {FONT}>{label}</text>'
    return s

def svg(w, h, isi):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><marker id="ujung" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{PANAH}"/></marker></defs>
{isi}
</svg>'''

# ---------- versi vertikal ----------
W, BW, BH, G = 840, 420, 128, 44
cx = 300; bx = cx - BW / 2
isi = [oval(cx, 48, 200, 56, "Mulai")]; y = 76 + G
for i in range(5):
    isi.append(panah([(cx, y - G), (cx, y - 3)])); isi.append(kotak(bx, y, BW, BH, *TAHAP[i])); y += BH + G
hw, hh = 165, 92; dcy = y + hh
isi.append(panah([(cx, y - G), (cx, dcy - hh - 3)])); isi.append(belah(cx, dcy, hw, hh))
bxk, bwk, bhk = 620, 190, 76
isi.append(panah([(cx + hw, dcy), (bxk - 3, dcy)], "Tidak", ((cx + hw + bxk) / 2, dcy - 10)))
isi.append(buntu(bxk, dcy - bhk / 2, bwk, bhk))
y = dcy + hh + G
isi.append(panah([(cx, dcy + hh), (cx, y - 3)], "Ya", (cx + 22, dcy + hh + 28)))
for i in range(5, 8):
    if i > 5: isi.append(panah([(cx, y - G), (cx, y - 3)]))
    isi.append(kotak(bx, y, BW, BH, *TAHAP[i])); y += BH + G
isi.append(panah([(cx, y - G), (cx, y - 3)])); isi.append(oval(cx, y + 28, 200, 56, "Selesai")); H = y + 56 + 20
(OUT / "flowchart_vertikal.svg").write_text(svg(W, H, "\n".join(isi)), encoding="utf-8")

# ---------- versi ringkas 2 kolom ----------
BW2, BH2 = 330, 128; C1, C2 = 205, 625; GY = 52
W2 = 1030; isi = [oval(C1, 46, 180, 52, "Mulai")]
r = [98 + 40]
isi.append(panah([(C1, 72), (C1, r[0] - 3)]))
def baris(i): return r[0] + i * (BH2 + GY)
def k(col, row, idx):
    cxx = C1 if col == 1 else C2; isi.append(kotak(cxx - BW2/2, baris(row), BW2, BH2, *TAHAP[idx]))
def kanan(row): yy = baris(row) + BH2/2; isi.append(panah([(C1 + BW2/2, yy), (C2 - BW2/2 - 3, yy)]))
def kiri(row): yy = baris(row) + BH2/2; isi.append(panah([(C2 - BW2/2, yy), (C1 + BW2/2 + 3, yy)]))
def turun(col, row): cxx = C1 if col == 1 else C2; isi.append(panah([(cxx, baris(row) + BH2), (cxx, baris(row + 1) - 3)]))
k(1, 0, 0); k(2, 0, 1); kanan(0); turun(2, 0)
k(2, 1, 2); k(1, 1, 3); kiri(1); turun(1, 1)
k(1, 2, 4)
hw2, hh2 = 150, 88; dcy2 = baris(2) + BH2/2
isi.append(belah(C2, dcy2, hw2, hh2))
isi.append(panah([(C1 + BW2/2, dcy2), (C2 - hw2 - 3, dcy2)]))
bw3, bh3 = 180, 72; bx3 = C2 + hw2 + 60
isi.append(panah([(C2 + hw2, dcy2), (bx3 - 3, dcy2)], "Tidak", ((C2 + hw2 + bx3) / 2, dcy2 - 10)))
isi.append(buntu(bx3, dcy2 - bh3/2, bw3, bh3))
k(2, 3, 5)
isi.append(panah([(C2, dcy2 + hh2), (C2, baris(3) - 3)], "Ya", (C2 + 22, dcy2 + hh2 + 22)))
k(1, 3, 6); kiri(3); turun(1, 3)
k(1, 4, 7)
yS = baris(4) + BH2/2
isi.append(panah([(C1 + BW2/2, yS), (C2 - 90 - 3, yS)])); isi.append(oval(C2, yS, 180, 52, "Selesai"))
H2 = baris(4) + BH2 + 24
(OUT / "flowchart_ringkas_2kolom.svg").write_text(svg(W2, H2, "\n".join(isi)), encoding="utf-8")
print("ok", (W, H), (W2, H2))
