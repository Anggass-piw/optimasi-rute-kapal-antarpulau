# optimasi-rute-kapal-antarpulau

Perencanaan rute dan jadwal kapal antarpulau: graf laut NetworkX, TSP 2-opt per rute, ekspor jadwal, dan estimasi konsumsi bahan bakar.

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
