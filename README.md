# optimasi-rute-kapal-antarpulau

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Perencanaan rute dan jadwal kapal antarpulau: graf laut NetworkX, TSP 2-opt per rute, ekspor jadwal, dan estimasi konsumsi bahan bakar.

![Preview optimasi-rute-kapal-antarpulau](assets/preview.png)

## Struktur Proyek

```
optimasi-rute-kapal-antarpulau/
├── .gitignore
├── requirements.txt
├── data/
│   ├── ports.csv
│   ├── sea_distances.csv
├── outputs/
├── src/
│   ├── fuel_estimator.py
│   ├── route_scheduler.py
│   ├── sea_graph.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/route_scheduler.py
python src/fuel_estimator.py
```

Jadwal tersimpan di `outputs/jadwal_kapal.csv`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
