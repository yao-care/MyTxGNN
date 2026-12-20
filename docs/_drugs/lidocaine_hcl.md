---
layout: default
title: Lidocaine Hcl
parent: Low Evidence (L4-L5)
nav_order: 571
evidence_level: L5
indication_count: 10
drugbank_id: DB00281
monitor_inn: "Lidocaine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "papillary conjunctivitis", "rosacea conjunctivitis", "exposure keratitis", "atopic conjunctivitis", "conjunctival disorder", "nephrotic syndrome", "non-human animal disease", "tinea corporis", "sporadic idiopathic steroid-resistant nephrotic syndrome"]
last_modified_at: 2026-12-20
description: "Lidocaine Hcl: indikasi baharu diramal Punctate epithelial keratoconjunctivitis (tahap bukti L5). Di Malaysia, pendaftaran NPRA: 21 (sah: 21)"
---

# Lidocaine Hcl
{: .fs-9 }

Tahap bukti: **L5** | Indikasi diramal: **10** 
{: .fs-6 .fw-300 }

---

## Isi kandungan
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Laporan penilaian ahli farmasi

</div>

## Lidocaine Hcl: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## Ringkasan Satu Ayat

Lidocaine HCl ialah agen anestetik tempatan dan antiaritmik yang digunakan secara meluas dengan **21 produk berdaftar** di Malaysia.
Larian analisis TxGNN semasa **tidak menjana sebarang ramalan ubat semula guna** untuk sebatian ini,
dan jurang data kritikal dalam mekanisme tindakan, indikasi yang diluluskan, dan maklumat keselamatan menghalang penilaian lengkap pada peringkat ini.

---

## Gambaran Pantas

| Item | Kandungan |
|------|-----------|
| Indikasi Asal | Tidak direkodkan dalam data tempatan |
| Indikasi Baharu Ramalan | Punctate epithelial keratoconjunctivitis |
| Skor Ramalan TxGNN | 0.9999 |
| Tahap Bukti | L5 – Tiada output ramalan model |
| Status Pasaran Malaysia | Dipasarkan (pendaftaran sah: 21 daripada 21) |
| Bilangan Pendaftaran | 21 (sah: 21) |
| Keputusan Disyorkan | Tahan |

---

## Mengapa Tiada Ramalan Tersedia?

Dalam Pakej Bukti ini, `drugbank_id` ialah `null`, bermakna saluran paip tidak dapat memetakan Lidocaine HCl ke nod graf pengetahuan. Tanpa sauh ini, model tidak menghasilkan calon penyakit yang disusun.

Selain itu, susunan `original_indications` adalah kosong dan `original_moa` tidak tersedia, menghilangkan konteks biologi yang diperlukan untuk mengesahkan sebarang rasional mekanistik walaupun jika ramalan ada.

Menurut bahagian “Mechanism of Action” maklumat preskripsi yang diluluskan oleh FDA Amerika Syarikat (Prescribing Information) bagi Lidocaine Hcl (terjemahan tidak rasmi): “Lidocaine menstabilkan membran neuron dengan merencat fluks ion yang diperlukan untuk permulaan dan pengaliran impuls, lalu menghasilkan tindakan anestetik setempat.” Teks asal bahasa Inggeris: "Lidocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: lidocaine hydrochloride prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a36a6de-40d5-41ba-bb5f-39d36c267b7f), versi 2026-09-24; diakses 2026-12-20). Berdasarkan pengetahuan farmakologi am, Lidocaine HCl ialah penyekat saluran natrium yang digunakan sebagai agen anestetik tempatan dan ubat antiaritmik Kelas Ib; bagaimanapun, maklumat ini tidak disahkan dalam Pakej Bukti yang diberikan dan tidak boleh digunakan untuk penilaian rasmi tanpa sumber yang disahkan.

---

## Bukti Ujian Klinikal

Pada masa ini tiada ujian klinikal terkait didaftarkan *(tiada indikasi ramalan untuk dicari)*.

---

## Bukti Kesusasteraan

Pada masa ini tiada kesusasteraan terkait tersedia *(tiada indikasi ramalan untuk dicari)*.

---

## Maklumat Pasaran Malaysia

Sejumlah **21 produk berdaftar** telah dikenal pasti melalui pertanyaan NPRA (tarikh pertanyaan: 2026-03-27). Bagaimanapun, butir lesen individu — termasuk nombor kebenaran, nama produk, bentuk dos, dan teks indikasi yang diluluskan — tidak diambil dalam set data semasa.

<!-- licenses:begin -->

| No. Pendaftaran | Nama Produk (NPRA, bahasa asal) | Jenis | Pemegang Pendaftaran | Status |
|------|------|------|------|------|
| MAL10080056AZ | Trachisan Lozenges Lidocaine HCl 8 mg | Bahan tunggal | DELFI MARKETING SDN.BHD. | Sah |

Jadual di atas menyenaraikan 1 daripada 21 pendaftaran NPRA bagi ubat ini.

<!-- licenses:end -->

---

## Pertimbangan Keselamatan

Sila rujuk sisipan pakej untuk maklumat keselamatan.

---

## Kesimpulan dan Langkah Seterusnya

**Keputusan: Tahan**

**Rasional:**
Penilaian ini tidak dapat diteruskan dengan bermakna kerana saluran paip TxGNN tidak menghasilkan calon ubat semula guna — akibat langsung daripada DrugBank ID yang hilang — dan semua medan data peringkat ubat (indikasi asal, mekanisme tindakan, amaran keselamatan, kontraindikasi, dan rekod lesen individu) adalah tidak hadir dalam Pakej Bukti semasa.

**Untuk diteruskan, yang berikut diperlukan:**

- **Selesaikan DrugBank ID**: Cari Lidocaine HCl di [DrugBank](https://www.drugbank.ca) (dijangka: DB00281) dan kemas kini medan `drugbank_id`, kemudian jalankan semula saluran paip ramalan TxGNN
- **Ambil butir lesen NPRA**: Pertanyaan daftar produk NPRA untuk semua 21 pendaftaran untuk mengisi nama produk, bentuk dos, dan teks indikasi yang diluluskan
- **Dapatkan data MOA dan keselamatan**: Tarik kemasukan DrugBank untuk farmakodinamik, mekanisme tindakan, amaran, kontraindikasi, dan interaksi ubat–ubat
- **Analisa sisipan pakej**: Muat turun PDF maklumat preskripsi yang diluluskan NPRA/pengilang untuk mengesahkan amaran dan kontraindikasi tempatan (Jurang Data DG001 — keterukan: Menyekat)
- **Jalankan semula pengumpulan bukti**: Setelah indikasi ramalan disahkan, picu pengumpul ClinicalTrials.gov dan PubMed untuk mengumpul kesusasteraan sokongan

> ⚠️ **Penafian YMYL**: Laporan ini adalah untuk rujukan penyelidikan sahaja dan tidak merupakan nasihat perubatan. Sebarang calon ubat semula guna mesti menjalani pengesahan klinikal sebelum aplikasi.

<!-- review:begin log -->

## Rekod Semakan

Berikut ialah log semakan halaman ini. Ayat yang menyatakan data mekanisme tindakan tidak tersedia telah diganti dengan petikan daripada maklumat preskripsi rasmi atau pangkalan data yang dipetik (dengan terjemahan tidak rasmi); ramalan model, tahap bukti dan kesimpulan tidak ditulis semula.

| Tarikh semakan | Perkara | Tindakan | Sumber |
|------|------|------|------|
| 2026-12-20 | Ayat “data mekanisme tindakan tidak tersedia” diganti dengan petikan maklumat preskripsi AS | Ayat bahawa data mekanisme tindakan tidak tersedia diganti dengan petikan bersumber | [DailyMed: lidocaine hydrochloride prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a36a6de-40d5-41ba-bb5f-39d36c267b7f) |

<!-- review:end log -->

## Penafian

Kandungan ini adalah untuk tujuan penyelidikan sahaja dan bukan nasihat perubatan.
Pengesahan klinikal diperlukan sebelum sebarang aplikasi klinikal.

---

