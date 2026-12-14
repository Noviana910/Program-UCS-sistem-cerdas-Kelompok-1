# Travel Planner – Uniform Cost Search (Kelompok 1, Sistem Cerdas)

Sistem mencari rute berjarak minimum (UCS) dari hotel ke destinasi wisata, menyaring hotel sesuai budget,
dan membandingkan UCS dengan A* dan GBFS.

## Menjalankan
```bash
pip install -r requirements.txt
streamlit run app.py                       # antarmuka web
python main.py --dest "Taman Laut Koral" "Kampung Batik" "Observatorium Bintang" --budget 600000   # CLI
python main.py --list                      # daftar lokasi
python -m unittest discover -s tests -v    # 11 unit test
python evaluate.py                         # bukti pengujian -> folder results/
python generate_data.py                    # (opsional) membuat ulang dataset
```
## Struktur
| File | Fungsi |
|---|---|
| `planner.py` | Graf, **UCS** (inti), A*, GBFS, rekomendasi hotel, itinerari |
| `app.py` / `main.py` | Antarmuka web / CLI |
| `viz.py` | Visualisasi graf dan rute |
| `evaluate.py`, `tests/` | Pengujian dan evaluasi |
| `data/` | `locations.csv` (24 node), `edges.csv` (45 edge, jarak km) |
