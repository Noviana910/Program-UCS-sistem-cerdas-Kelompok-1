## A. Skenario pencarian UCS

| Skenario | Awal | Tujuan | Jalur UCS | Jarak (km) | Node di-expand |
|---|---|---|---|---:|---:|
| S1 | Hotel Melati Asri | Taman Laut Koral | Hotel Melati Asri → Museum Maritim → Taman Laut Koral | 9.7 | 9 |
| S2 | Pusat Kota Suites | Observatorium Bintang | Pusat Kota Suites → Kebun Raya Lestari → Observatorium Bintang | 10.2 | 12 |
| S3 | Losmen Pelangi | Taman Satwa Nusantara | Losmen Pelangi → Hotel Cendana → Danau Cermin → Villa Danau → Taman Satwa Nusantara | 14.8 | 19 |
| S4 | Batik Inn | Bukit Pelangi | Batik Inn → Candi Sari Wangi → Danau Cermin → Bukit Pelangi | 17.3 | 23 |
| S5 | Villa Danau | Pantai Pasir Emas | Villa Danau → Danau Cermin → Hotel Cendana → Losmen Pelangi → Benteng Lawas → Hotel Melati Asri → Pantai Pasir Emas | 23.9 | 22 |

## B. Perbandingan UCS vs A* vs GBFS (graf & skenario sama)

| Skenario | UCS km | A* km | GBFS km | Expand UCS | Expand A* | Expand GBFS | GBFS optimal? |
|---|---:|---:|---:|---:|---:|---:|:--:|
| S1 | 9.7 | 9.7 | 9.7 | 9 | 3 | 3 | ya |
| S2 | 10.2 | 10.2 | 10.2 | 12 | 3 | 3 | ya |
| S3 | 14.8 | 14.8 | 14.8 | 19 | 6 | 5 | ya |
| S4 | 17.3 | 17.3 | 17.3 | 23 | 6 | 4 | ya |
| S5 | 23.9 | 23.9 | 27.4 | 22 | 12 | 7 | TIDAK |

**Agregat 128 pasangan hotel–destinasi (8 hotel × 16 destinasi):**

| Algoritma | Rata-rata jarak (km) | Rata-rata node di-expand | Jumlah jalur optimal |
|---|---:|---:|---:|
| UCS | 12.52 | 13.0 | 128/128 |
| A* | 12.52 | 5.8 | 128/128 |
| GBFS | 12.98 | 4.0 | 95/128 |

## C. Rekomendasi hotel – Budget Rp600.000 (destinasi: Taman Laut Koral, Kampung Batik, Observatorium Bintang)

| Hotel | Harga/malam | Total jarak (km) | Status | Ranking |
|---|---:|---:|---|:--:|
| Pusat Kota Suites | Rp600.000 | 24.2 | Dalam budget | 1 |
| Batik Inn | Rp450.000 | 30.5 | Dalam budget | 2 |
| Hotel Melati Asri | Rp350.000 | 42.6 | Dalam budget | 3 |
| Hotel Cendana | Rp550.000 | 47.1 | Dalam budget | 4 |
| Losmen Pelangi | Rp300.000 | 49.3 | Dalam budget | 5 |
| Grand Samudra | Rp850.000 | 33.5 | Di luar budget | - |
| Bintang Resort | Rp1.200.000 | 38.2 | Di luar budget | - |
| Villa Danau | Rp750.000 | 56.1 | Di luar budget | - |

## C. Rekomendasi hotel – Budget Rp400.000 (destinasi: Taman Laut Koral, Kampung Batik, Observatorium Bintang)

| Hotel | Harga/malam | Total jarak (km) | Status | Ranking |
|---|---:|---:|---|:--:|
| Hotel Melati Asri | Rp350.000 | 42.6 | Dalam budget | 1 |
| Losmen Pelangi | Rp300.000 | 49.3 | Dalam budget | 2 |
| Pusat Kota Suites | Rp600.000 | 24.2 | Di luar budget | - |
| Batik Inn | Rp450.000 | 30.5 | Di luar budget | - |
| Grand Samudra | Rp850.000 | 33.5 | Di luar budget | - |
| Bintang Resort | Rp1.200.000 | 38.2 | Di luar budget | - |
| Hotel Cendana | Rp550.000 | 47.1 | Di luar budget | - |
| Villa Danau | Rp750.000 | 56.1 | Di luar budget | - |

## C. Rekomendasi hotel – Budget Rp250.000 (destinasi: Taman Laut Koral, Kampung Batik, Observatorium Bintang)

| Hotel | Harga/malam | Total jarak (km) | Status | Ranking |
|---|---:|---:|---|:--:|
| Pusat Kota Suites | Rp600.000 | 24.2 | Di luar budget | - |
| Batik Inn | Rp450.000 | 30.5 | Di luar budget | - |
| Grand Samudra | Rp850.000 | 33.5 | Di luar budget | - |
| Bintang Resort | Rp1.200.000 | 38.2 | Di luar budget | - |
| Hotel Melati Asri | Rp350.000 | 42.6 | Di luar budget | - |
| Hotel Cendana | Rp550.000 | 47.1 | Di luar budget | - |
| Losmen Pelangi | Rp300.000 | 49.3 | Di luar budget | - |
| Villa Danau | Rp750.000 | 56.1 | Di luar budget | - |

*Tidak ada hotel yang sesuai budget.*

## D. Itinerari dari Pusat Kota Suites

Urutan: Pusat Kota Suites → Kampung Batik → Galeri Seni Modern → Taman Laut Koral → Galeri Seni Modern → Kampung Batik → Pusat Kota Suites → Kebun Raya Lestari → Observatorium Bintang → Kebun Raya Lestari → Pusat Kota Suites

Total: 43.0 km (pulang-pergi)