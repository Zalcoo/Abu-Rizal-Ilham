"""
=====================================================================
 PROGRAM ANALISIS STATISTIKA DESKRIPTIF
 Studi Kasus  : Kurs Referensi JISDOR (Jakarta Interbank Spot Dollar
                Rate) Bank Indonesia, periode Januari - Mei 2026
 Sumber data  : https://www.bi.go.id/id/statistik/informasi-kurs/
                jisdor/default.aspx
=====================================================================
Program ini menghitung:
 1. Mean, Median, Modus
 2. Hubungan Mean-Median-Modus, Skewness & Kurtosis
 3. Ukuran Posisi: Kuartil, Desil, Persentil
 4. Rata-rata Tertimbang & Rata-rata Geometrik
 5. Penyebaran Data: Range, Varians, Simpangan Baku
 6. Skor Z & Koefisien Ragam (Variasi)
=====================================================================
"""

import math
from collections import Counter
import numpy as np
from scipy import stats

# =====================================================================
# 0. DATA  -> (tanggal, kurs JISDOR dalam Rupiah)
# =====================================================================
data = [
    ("02/01/2026", 16725), ("05/01/2026", 16748), ("06/01/2026", 16762),
    ("07/01/2026", 16785), ("08/01/2026", 16801), ("09/01/2026", 16834),
    ("12/01/2026", 16853), ("13/01/2026", 16875), ("14/01/2026", 16871),
    ("15/01/2026", 16880), ("19/01/2026", 16935), ("20/01/2026", 16981),
    ("21/01/2026", 16963), ("22/01/2026", 16902), ("23/01/2026", 16838),
    ("26/01/2026", 16779), ("27/01/2026", 16801), ("28/01/2026", 16723),
    ("29/01/2026", 16786), ("30/01/2026", 16796), ("02/02/2026", 16800),
    ("03/02/2026", 16777), ("04/02/2026", 16775), ("05/02/2026", 16826),
    ("06/02/2026", 16887), ("09/02/2026", 16838), ("10/02/2026", 16799),
    ("11/02/2026", 16781), ("12/02/2026", 16826), ("13/02/2026", 16844),
    ("18/02/2026", 16884), ("19/02/2026", 16925), ("20/02/2026", 16885),
    ("23/02/2026", 16818), ("24/02/2026", 16830), ("25/02/2026", 16813),
    ("26/02/2026", 16758), ("27/02/2026", 16779), ("02/03/2026", 16848),
    ("03/03/2026", 16870), ("04/03/2026", 16911), ("05/03/2026", 16886),
    ("06/03/2026", 16919), ("09/03/2026", 16974), ("10/03/2026", 16879),
    ("11/03/2026", 16867), ("12/03/2026", 16899), ("13/03/2026", 16934),
    ("16/03/2026", 16990), ("17/03/2026", 16982), ("25/03/2026", 16905),
    ("26/03/2026", 16903), ("27/03/2026", 16957), ("30/03/2026", 16993),
    ("31/03/2026", 16999), ("01/04/2026", 17002), ("02/04/2026", 17015),
    ("06/04/2026", 17037), ("07/04/2026", 17092), ("08/04/2026", 17009),
    ("09/04/2026", 17082), ("10/04/2026", 17112), ("13/04/2026", 17122),
    ("14/04/2026", 17135), ("15/04/2026", 17141), ("16/04/2026", 17142),
    ("17/04/2026", 17189), ("20/04/2026", 17176), ("21/04/2026", 17142),
    ("22/04/2026", 17179), ("23/04/2026", 17308), ("24/04/2026", 17278),
    ("27/04/2026", 17227), ("28/04/2026", 17245), ("29/04/2026", 17324),
    ("30/04/2026", 17378), ("04/05/2026", 17368), ("05/05/2026", 17425),
    ("06/05/2026", 17405), ("07/05/2026", 17362), ("08/05/2026", 17375),
    ("11/05/2026", 17415), ("12/05/2026", 17514), ("13/05/2026", 17496),
    ("18/05/2026", 17666), ("19/05/2026", 17719), ("20/05/2026", 17685),
    ("21/05/2026", 17673), ("22/05/2026", 17717), ("25/05/2026", 17743),
    ("26/05/2026", 17789), ("29/05/2026", 17883),
]

kurs = np.array([v for _, v in data], dtype=float)
n = len(kurs)


def judul(teks):
    print("\n" + "=" * 72)
    print(teks)
    print("=" * 72)


def sub(teks):
    print("\n--- " + teks + " ---")


judul("DATA: KURS REFERENSI JISDOR BANK INDONESIA (JAN - MEI 2026)")
print(f"Jumlah data (n)            : {n} hari")
print(f"Periode                    : {data[0][0]}  s.d.  {data[-1][0]}")
print(f"Nilai terendah             : Rp {kurs.min():,.0f}".replace(",", "."))
print(f"Nilai tertinggi            : Rp {kurs.max():,.0f}".replace(",", "."))


# =====================================================================
# 1. MEAN, MEDIAN, MODUS (DATA TUNGGAL / MENTAH)
# =====================================================================
judul("1. NILAI RATA-RATA HITUNG (MEAN), MEDIAN, MODUS")

mean_raw = kurs.mean()
median_raw = float(np.median(kurs))
counter = Counter(kurs.tolist())
freq_max = max(counter.values())
modus_raw = sorted([k for k, v in counter.items() if v == freq_max])

sub("Data Tunggal (data mentah, belum dikelompokkan)")
print(f"Mean    (x̄) = Σx / n           = {mean_raw:,.2f}".replace(",", "."))
print(f"Median  (Me)                   = {median_raw:,.2f}".replace(",", "."))
if freq_max == 1:
    print("Modus   (Mo)                   = tidak ada nilai yang berulang")
else:
    daftar = ", ".join(f"{m:,.0f}".replace(",", ".") for m in modus_raw)
    print(f"Modus   (Mo)                   = {daftar}  (masing-masing muncul {freq_max}x)")
    print(f"  -> Data MULTIMODAL ({len(modus_raw)} nilai modus). Karena itu modus juga")
    print("     dihitung ulang dari tabel distribusi frekuensi (Bagian 1b) agar lebih")
    print("     representatif.")


# =====================================================================
# 1b. TABEL DISTRIBUSI FREKUENSI (Aturan Sturges) + Mean/Median/Modus
#     versi data berkelompok
# =====================================================================
sub("Tabel Distribusi Frekuensi (Aturan Sturges) & Statistik Data Berkelompok")

k = math.ceil(1 + 3.322 * math.log10(n))                 # jumlah kelas
xmin, xmax = int(kurs.min()), int(kurs.max())
c = math.ceil((xmax - xmin + 1) / k)                      # panjang kelas
batas_bawah = [xmin + i * c for i in range(k)]
batas_atas = [b + c - 1 for b in batas_bawah]

freks = []
for bb, ba in zip(batas_bawah, batas_atas):
    f = int(((kurs >= bb) & (kurs <= ba)).sum())
    freks.append(f)

titik_tengah = [(bb + ba) / 2 for bb, ba in zip(batas_bawah, batas_atas)]
fk = np.cumsum(freks).tolist()                            # frek. kumulatif

print(f"Jumlah kelas (k) = 1 + 3.322 log n  -> k = {k}")
print(f"Panjang kelas (c) = (range+1)/k     -> c = {c}\n")
print(f"{'No':<3}{'Interval Kelas':<20}{'fi':>5}{'xi (titik tgh)':>16}{'fk':>6}")
for i in range(k):
    print(f"{i+1:<3}{batas_bawah[i]}-{batas_atas[i]:<13}{freks[i]:>5}{titik_tengah[i]:>16,.1f}{fk[i]:>6}".replace(",", "."))
print(f"{'':<23}{sum(freks):>5}   (Total = n)")

# --- Mean data berkelompok ---
mean_grp = sum(f * x for f, x in zip(freks, titik_tengah)) / n

# --- Median data berkelompok ---
letak_median = n / 2
idx_med = next(i for i, kum in enumerate(fk) if kum >= letak_median)
L_med = batas_bawah[idx_med] - 0.5
F_med = fk[idx_med - 1] if idx_med > 0 else 0
f_med = freks[idx_med]
median_grp = L_med + ((letak_median - F_med) / f_med) * c

# --- Modus data berkelompok ---
idx_mo = freks.index(max(freks))
L_mo = batas_bawah[idx_mo] - 0.5
d1 = freks[idx_mo] - (freks[idx_mo - 1] if idx_mo > 0 else 0)
d2 = freks[idx_mo] - (freks[idx_mo + 1] if idx_mo < k - 1 else 0)
modus_grp = L_mo + (d1 / (d1 + d2)) * c

print(f"\nMean data berkelompok    (x̄) = {mean_grp:,.2f}".replace(",", "."))
print(f"Median data berkelompok (Me) = {median_grp:,.2f}".replace(",", "."))
print(f"Modus data berkelompok  (Mo) = {modus_grp:,.2f}".replace(",", "."))
print("(Nilai di atas dipakai sebagai acuan utama Mean/Median/Modus karena")
print(" data mentah bersifat multimodal.)")


# =====================================================================
# 2. HUBUNGAN MEAN, MEDIAN, MODUS, SKEWNESS & KURTOSIS
# =====================================================================
judul("2. HUBUNGAN PEMUSATAN DATA: SIMETRIS/ASIMETRIS, SKEWNESS & KURTOSIS")

std_pop = float(kurs.std(ddof=0))
sk_pearson1 = (mean_grp - modus_grp) / std_pop
sk_pearson2 = 3 * (mean_grp - median_grp) / std_pop
sk_moment = float(stats.skew(kurs))                 # moment-based skewness
kurt_excess = float(stats.kurtosis(kurs, fisher=True))   # excess kurtosis (normal=0)
kurt_pearson = kurt_excess + 3                              # kurtosis Pearson (normal=3)

sub("Perbandingan Mean, Median, Modus (data berkelompok)")
print(f"Mean = {mean_grp:,.2f}  |  Median = {median_grp:,.2f}  |  Modus = {modus_grp:,.2f}".replace(",", "."))
if mean_grp > median_grp > modus_grp:
    bentuk = "Mean > Median > Modus  -> distribusi menjulur ke KANAN (positive skew)"
elif mean_grp < median_grp < modus_grp:
    bentuk = "Mean < Median < Modus  -> distribusi menjulur ke KIRI (negative skew)"
else:
    bentuk = "Mean ~ Median ~ Modus  -> distribusi mendekati SIMETRIS"
print(bentuk)

sub("Koefisien Kemiringan (Skewness)")
print(f"Koef. Kemiringan Pearson 1 = (Mean-Modus)/s   = {sk_pearson1:.4f}")
print(f"Koef. Kemiringan Pearson 2 = 3(Mean-Median)/s = {sk_pearson2:.4f}")
print(f"Skewness (moment, data tunggal)               = {sk_moment:.4f}")
if abs(sk_moment) < 0.5:
    ket_skew = "relatif SIMETRIS"
elif sk_moment > 0:
    ket_skew = "menjulur KANAN / positive skew (ekor panjang ke nilai besar)"
else:
    ket_skew = "menjulur KIRI / negative skew (ekor panjang ke nilai kecil)"
print(f"  -> Interpretasi: distribusi {ket_skew}")

sub("Kurtosis (Keruncingan)")
print(f"Kurtosis Pearson (normal = 3)      = {kurt_pearson:.4f}")
print(f"Excess Kurtosis  (normal = 0)      = {kurt_excess:.4f}")
if kurt_excess > 0:
    ket_kurt = "LEPTOKURTIK (puncak lebih tinggi/runcing daripada distribusi normal)"
elif kurt_excess < 0:
    ket_kurt = "PLATIKURTIK (puncak lebih rendah/datar daripada distribusi normal)"
else:
    ket_kurt = "MESOKURTIK (setara distribusi normal)"
print(f"  -> Interpretasi: distribusi {ket_kurt}")


# =====================================================================
# 3. UKURAN POSISI: KUARTIL, DESIL, PERSENTIL
# =====================================================================
judul("3. PENGUKURAN POSISI: KUARTIL, DESIL, PERSENTIL")


def posisi_berkelompok(letak):
    """Hitung nilai pada posisi tertentu (letak = posisi data ke-berapa) dgn
    interpolasi data berkelompok dari tabel distribusi frekuensi."""
    idx = next(i for i, kum in enumerate(fk) if kum >= letak)
    L = batas_bawah[idx] - 0.5
    F = fk[idx - 1] if idx > 0 else 0
    f = freks[idx]
    return L + ((letak - F) / f) * c


sub("Kuartil (Q1, Q2/Median, Q3) - data berkelompok")
for i in (1, 2, 3):
    letak = i * n / 4
    nilai = posisi_berkelompok(letak)
    nilai_tunggal = float(np.percentile(kurs, i * 25, method="linear"))
    print(f"Q{i} -> data berkelompok = {nilai:,.2f}   |   data tunggal (interpolasi) = {nilai_tunggal:,.2f}".replace(",", "."))

sub("Desil (D1 - D9) - data berkelompok")
for i in range(1, 10):
    letak = i * n / 10
    nilai = posisi_berkelompok(letak)
    print(f"D{i} = {nilai:,.2f}".replace(",", "."))

sub("Persentil (contoh: P10, P25, P50, P75, P90, P95) - data berkelompok")
for i in (10, 25, 50, 75, 90, 95):
    letak = i * n / 100
    nilai = posisi_berkelompok(letak)
    print(f"P{i} = {nilai:,.2f}".replace(",", "."))


# =====================================================================
# 4. RATA-RATA TERTIMBANG & RATA-RATA GEOMETRIK
# =====================================================================
judul("4. RATA-RATA TERTIMBANG & RATA-RATA GEOMETRIK")

sub("Rata-rata Tertimbang  x̄w = Σ(wi.xi) / Σwi")
print("(Menggunakan frekuensi tiap kelas pada tabel distribusi frekuensi")
print(" sebagai bobot wi, dan titik tengah kelas sebagai xi)")
bobot_total = sum(freks)
jumlah_wx = sum(f * x for f, x in zip(freks, titik_tengah))
rt_tertimbang = jumlah_wx / bobot_total
print(f"Σ(wi.xi) = {jumlah_wx:,.2f}   Σwi = {bobot_total}".replace(",", "."))
print(f"Rata-rata Tertimbang (x̄w) = {rt_tertimbang:,.2f}".replace(",", "."))
print("(Catatan: nilainya identik dengan Mean data berkelompok, karena pada")
print(" dasarnya mean data berkelompok ADALAH rata-rata tertimbang.)")

sub("Rata-rata Geometrik  G = (x1.x2...xn)^(1/n)")
log_kurs = np.log(kurs)
G = float(np.exp(log_kurs.mean()))
print(f"Rata-rata Geometrik seluruh data (G) = {G:,.2f}".replace(",", "."))

sub("Rata-rata Geometrik Pertumbuhan Harian (penerapan pada data perubahan kurs)")
pertumbuhan = (kurs[-1] / kurs[0]) ** (1 / (n - 1))
print(f"Faktor pertumbuhan rata-rata per hari kerja = {pertumbuhan:.6f}")
print(f"-> Rata-rata kenaikan kurs JISDOR per hari kerja = {(pertumbuhan-1)*100:.4f}%")
print(f"   (dari Rp {kurs[0]:,.0f} pada {data[0][0]} menjadi Rp {kurs[-1]:,.0f} pada {data[-1][0]})".replace(",", "."))


# =====================================================================
# 5. PENYEBARAN DATA: RANGE, VARIANS, SIMPANGAN BAKU
# =====================================================================
judul("5. PENYEBARAN DATA: RANGE, VARIANS, SIMPANGAN BAKU")

range_ = float(kurs.max() - kurs.min())
var_pop = float(kurs.var(ddof=0))
var_sampel = float(kurs.var(ddof=1))
std_sampel = float(kurs.std(ddof=1))

print(f"Range (Jangkauan)              = {range_:,.2f}".replace(",", "."))
print(f"Varians / Ragam (populasi)     = {var_pop:,.2f}".replace(",", "."))
print(f"Varians / Ragam (sampel)       = {var_sampel:,.2f}".replace(",", "."))
print(f"Simpangan Baku (populasi)      = {std_pop:,.2f}".replace(",", "."))
print(f"Simpangan Baku (sampel)        = {std_sampel:,.2f}".replace(",", "."))


# =====================================================================
# 6. SKOR Z & KOEFISIEN RAGAM (COEFFICIENT OF VARIATION)
# =====================================================================
judul("6. SKOR Z DAN KOEFISIEN RAGAM (CV)")

z_scores = (kurs - mean_raw) / std_pop
cv = (std_pop / mean_raw) * 100

sub("Skor Z (5 data pertama & 5 data terakhir)")
print(f"{'Tanggal':<12}{'Kurs':>10}{'Skor Z':>10}")
for i in list(range(5)) + list(range(n - 5, n)):
    print(f"{data[i][0]:<12}{data[i][1]:>10,.0f}{z_scores[i]:>10.3f}".replace(",", "."))

idx_max = int(np.argmax(np.abs(z_scores)))
kurs_max_str = f"{data[idx_max][1]:,.0f}".replace(",", ".")
print(f"\nData dengan |Skor Z| terbesar : {data[idx_max][0]}, kurs = "
      f"Rp {kurs_max_str}, Z = {z_scores[idx_max]:.3f}")

sub("Koefisien Ragam / Coefficient of Variation")
print(f"CV = (Simpangan Baku / Mean) x 100% = {cv:.4f}%")
if cv < 10:
    ket_cv = "sangat homogen (variasi rendah)"
elif cv < 30:
    ket_cv = "cukup homogen (variasi sedang)"
else:
    ket_cv = "heterogen (variasi tinggi)"
print(f"-> Tingkat variasi data kurs JISDOR Jan-Mei 2026 termasuk {ket_cv}.")

judul("SELESAI")
