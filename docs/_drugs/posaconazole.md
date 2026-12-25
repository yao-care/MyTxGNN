---
layout: default
title: Posaconazole
parent: Low Evidence (L4-L5)
nav_order: 589
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "POSACONAZOLE"
predicted_indications: ["pneumocystosis"]
description: "Posaconazole: indikasi baharu diramal Pneumocystosis (tahap bukti L5). Di Malaysia, pendaftaran NPRA: 3 (sah: 3)"
---

# Posaconazole
{: .fs-9 }

Tahap bukti: **L5** | Indikasi diramal: **1** 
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

## Posaconazole: Pneumocystosis
{: .text-alpha }

## Ringkasan Satu Ayat

Posaconazole ialah ubat antikulat kumpulan triazole yang pada asalnya digunakan untuk merawat pelbagai jangkitan kulat seperti kandidiasis, aspergillosis, histoplasmosis dan sporotrikosis.
Model TxGNN meramalkan ia mungkin berkesan untuk **pneumocystosis**, tetapi sokongan buktinya masih lemah: terdapat **1 ujian klinikal** (tidak menguji posaconazole secara langsung) dan **5 penerbitan** (kebanyakannya ulasan umum).

---

## Gambaran Keseluruhan

| Perkara | Kandungan |
|------|------|
| Indikasi Asal | Tidak direkodkan dalam data tempatan |
| Indikasi Baharu Diramal | Pneumocystosis |
| Skor Ramalan TxGNN | 0.9977 |
| Tahap Bukti | L5 |
| Status Pasaran di Malaysia | Dipasarkan (pendaftaran sah: 3 daripada 3) |
| Bilangan Pendaftaran | 3 (sah: 3) |
| Keputusan Disyorkan | Hold (Tahan) |

---

## Mengapa Ramalan Ini Munasabah?

Menurut bahagian “Mechanism of Action” dan “Microbiology” maklumat preskripsi yang diluluskan oleh FDA Amerika Syarikat (Prescribing Information) bagi Posaconazole (terjemahan tidak rasmi): “Posaconazole ialah agen antikulat azol. […] Posaconazole menyekat sintesis ergosterol, komponen utama membran sel kulat, melalui perencatan enzim lanosterol 14α-demetilase yang bergantung kepada sitokrom P-450 yang bertanggungjawab untuk penukaran lanosterol kepada ergosterol dalam membran sel kulat. Ini mengakibatkan pengumpulan prekursor sterol termetil dan pengurangan ergosterol dalam membran sel, sekali gus melemahkan struktur dan fungsi membran sel kulat.” Teks asal bahasa Inggeris: "Posaconazole is an azole antifungal agent. […] Posaconazole blocks the synthesis of ergosterol, a key component of the fungal cell membrane, through the inhibition of cytochrome P-450 dependent enzyme lanosterol 14α-demethylase responsible for the conversion of lanosterol to ergosterol in the fungal cell membrane. This results in an accumulation of methylated sterol precursors and a depletion of ergosterol within the cell membrane thus weakening the structure and function of the fungal cell membrane." ([DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84), versi 2026-02-13; diakses 2026-11-19). Berdasarkan pengetahuan umum, posaconazole ialah antikulat triazole yang menghalang enzim lanosterol 14-alfa-demetilase (CYP51), lalu menyekat sintesis ergosterol dalam membran sel kulat.

Namun, *Pneumocystis jirovecii* tidak mempunyai ergosterol dalam membran selnya dan menggunakan kolesterol serta sterol lain. Oleh itu, mekanisme azole hanya mempunyai asas biologi yang sangat terhad untuk organisma ini. Skor yang sangat tinggi (0.9977) datang daripada model TxGNN (pembelajaran mendalam) dan mungkin mencerminkan persamaan yang dipelajari oleh model antara penyakit berkaitan, bukan bukti biologi.

Hubungan antara indikasi asal dengan indikasi baharu juga masih belum dinilai secara terperinci. Ramalan ini harus dianggap sebagai hipotesis yang perlu disahkan dan bukan petunjuk keberkesanan.

---

## Bukti Ujian Klinikal

| Nombor Ujian | Fasa | Status | Pendaftaran | Penemuan Utama |
|---------|------|------|------|---------|
| [NCT04368559](https://clinicaltrials.gov/study/NCT04368559) | Fasa 3 | Selesai | 602 | Rezafungin IV berbanding rejimen antimikrob standard untuk mencegah penyakit kulat invasif selepas pemindahan darah dan sumsum tulang alogenik. Ujian ini **tidak menguji posaconazole** dan tidak memberi bukti langsung untuk pneumocystosis. |

---

## Bukti Literatur

| PMID | Tahun | Jenis | Jurnal | Penemuan Utama |
|------|-----|------|------|---------|
| [41232547](https://pubmed.ncbi.nlm.nih.gov/41232547/) | 2026 | Ulasan | The Lancet Infectious Diseases | Cadangan amalan terbaik British Society for Medical Mycology (kemas kini 2025) untuk diagnosis penyakit kulat serius; tertumpu pada kaedah diagnostik bukan kultur |
| [41362140](https://pubmed.ncbi.nlm.nih.gov/41362140/) | 2025 | Ulasan | Zhonghua Jie He He Hu Xi Za Zhi | Garis panduan China (edisi 2025) untuk diagnosis dan pengurusan penyakit kulat pulmonari invasif |
| [26901377](https://pubmed.ncbi.nlm.nih.gov/26901377/) | 2016 | Ulasan | Swiss Medical Weekly | Gambaran keseluruhan kandidiasis, aspergillosis, kriptokokosis dan pneumonia Pneumocystis invasif; profilaksis posaconazole aktif terhadap kulat acuan mengurangkan jangkitan pada pesakit hemato-onkologi berisiko tinggi |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Ulasan | Clinical Pharmacokinetics | Penembusan agen anti-infeksi, termasuk antikulat, ke dalam cecair lapisan epitelium pulmonari |

Tiada daripada penerbitan ini ialah ujian terkawal rawak yang menilai posaconazole untuk pneumocystosis.

## Maklumat Pasaran di Malaysia

<!-- licenses:begin -->

| No. Pendaftaran | Nama Produk (NPRA, bahasa asal) | Jenis | Pemegang Pendaftaran | Status |
|------|------|------|------|------|
| MAL16045045ACRZ | Noxafil 100mg Modified Release Tablet | Bahan tunggal | MERCK SHARP & DOHME (MALAYSIA) SDN. BHD. | Sah |
| MAL20091932ACRZ | NOXAFIL ORAL SUSPENSION | Bahan tunggal | MERCK SHARP & DOHME (MALAYSIA) SDN. BHD. | Sah |
| MAL23036027AZ | POSACONAZOLE DR. REDDY'S (Posaconazole 100 mg Modified Release tablets) | Bahan tunggal | Dr. Reddy`s Laboratories Malaysia Sdn. Bhd. | Sah |

<!-- licenses:end -->

---

<!-- review:begin my-lf-20261225-posaconazole-1 -->

## Ringkasan Fakta Pendaftaran NPRA di Malaysia

Jadual ini dijana oleh program daripada data pendaftaran NPRA yang digunakan dalam laporan ini. Bagi Posaconazole, data mengandungi 3 pendaftaran: 3 masih sah dan 0 telah dibatalkan atau tidak lagi tersenarai. Angka dalam jadual hanya mengira pendaftaran yang masih sah, dan nilai dalam lajur «Nilai» disalin daripada teks asal NPRA tanpa diterjemahkan.

| Kategori | Nilai (teks asal NPRA) | Pendaftaran yang sah |
|------|------|------|
| Pemegang pendaftaran | MERCK SHARP & DOHME (MALAYSIA) SDN. BHD. | 2 |
| Pemegang pendaftaran | Dr. Reddy`s Laboratories Malaysia Sdn. Bhd. | 1 |
| Kategori produk NPRA | NEW CHEMICAL ENTITY | 2 |
| Kategori produk NPRA | PRESCRIPTION | 1 |
| Jenis pendaftaran | PRODUCT APPROVED | 3 |

Sumber: pendaftaran produk NPRA mengikut data yang digunakan dalam laporan ini; dikira daripada 3 pendaftaran yang masih sah di Malaysia. Program mengira semula jadual ini setiap kali data pendaftaran berubah. Disemak pada 2026-12-25

<!-- review:end my-lf-20261225-posaconazole-1 -->

## Pertimbangan Keselamatan

**Interaksi Ubat** (pertanyaan selesai; 100 interaksi direkodkan, sebahagian disenaraikan di sini):

- **Major**: loperamide, triamcinolone, budesonide
- **Moderate**: famotidine, ranitidine, cimetidine, omeprazole, rabeprazole, hydrocortisone, dexamethasone, betamethasone, aprepitant, clarithromycin, saxagliptin, bisacodyl, picosulfuric acid, polyethylene glycol (3350 dengan elektrolit)

Untuk amaran utama dan kontraindikasi, sila rujuk risalah maklumat produk.

---

## Kesimpulan dan Langkah Seterusnya

**Keputusan: Hold (Tahan)**

**Justifikasi:**
- Ramalan hanya bersandarkan model TxGNN (pembelajaran mendalam): skor tinggi tetapi mungkin mencerminkan persamaan yang dipelajari model antara penyakit berkaitan, bukan bukti biologi. Tiada ujian klinikal atau kajian yang menilai posaconazole untuk pneumocystosis. Asas mekanisme juga lemah kerana *Pneumocystis* tidak mempunyai ergosterol. Ubat ini dipasarkan di Malaysia dengan 3 lesen sah daripada 3 lesen.

**Untuk meneruskan, perkara berikut diperlukan:**
- Data mekanisme tindakan (MOA) yang lengkap daripada DrugBank
- Risalah maklumat produk daripada NPRA untuk amaran dan kontraindikasi (data keselamatan masih belum lengkap dan menghalang saringan keselamatan)
- Bukti praklinikal atau klinikal yang menilai posaconazole secara langsung terhadap *Pneumocystis*
- Penilaian status pendaftaran dan ketersediaan di Malaysia
- Penilaian keserasian laluan pentadbiran dan kesan interaksi ubat yang bermakna secara klinikal

<!-- review:begin log -->

## Rekod Semakan

Berikut ialah rekod semakan halaman ini: kenyataan yang disemak terhadap data pendaftaran produk NPRA (data.gov.my). Pembetulan terhad kepada kenyataan fakta asas; ramalan model, tahap bukti dan kesimpulan tidak ditulis semula. Ayat yang menyatakan data mekanisme tindakan tidak tersedia telah diganti dengan petikan daripada maklumat preskripsi rasmi atau pangkalan data yang dipetik (dengan terjemahan tidak rasmi).

| Tarikh semakan | Perkara | Tindakan | Sumber |
|------|------|------|------|
| 2026-11-19 | Ayat “data mekanisme tindakan tidak tersedia” diganti dengan petikan maklumat preskripsi AS | Ayat bahawa data mekanisme tindakan tidak tersedia diganti dengan petikan bersumber | [DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84) |
| 2026-12-25 | Ringkasan fakta pendaftaran NPRA di Malaysia (dikira daripada 3 pendaftaran yang sah) | Bahagian bersumber ditambah | [NPRA — Pendaftaran produk (QUEST3+)](https://npra.gov.my/index.php/en/) |

<!-- review:end log -->

## Penafian

Kandungan ini adalah untuk tujuan penyelidikan sahaja dan bukan nasihat perubatan.
Pengesahan klinikal diperlukan sebelum sebarang aplikasi klinikal.

---

