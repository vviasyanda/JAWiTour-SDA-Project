# JAWiTour – Aplikasi Informasi Wisata Jawa Timur Berbasis Struktur Data dan Algoritma
Project Mata Kuliah Struktur Data dan Algoritma - Sains Data

## Anggota Kelompok

| Nama | NIM | GitHub |
|---|---|---|
| Diva Cahya Fatikhah | 23031554206 | [@divacahya21](https://github.com/divacahya21) |
| Rosdiana Vivia Syandana | 23031554171 | [@vviasyanda](https://github.com/vviasyanda) |
| Eka Arinda Wulandari | 23031554185 | [@ekaarinda](https://github.com/ekaarinda) |

## Deskripsi Proyek

JAWiTour merupakan aplikasi desktop berbasis Python yang menyediakan informasi mengenai berbagai destinasi wisata di Jawa Timur. Aplikasi ini dikembangkan untuk memudahkan pengguna dalam mencari dan mengeksplorasi destinasi wisata berdasarkan nama, daerah, kategori, serta rating.

Pengembangan aplikasi ini mengimplementasikan konsep Struktur Data dan Algoritma, yaitu Singly Linked List sebagai struktur penyimpanan data, Merge Sort sebagai algoritma pengurutan, dan Binary Search sebagai algoritma pencarian destinasi wisata.

Aplikasi dilengkapi dengan antarmuka grafis menggunakan Tkinter, sistem registrasi dan login, fitur pencarian dan penyaringan destinasi wisata, serta pemberian rating dan feedback oleh pengguna.

## Tujuan Proyek

- Mengimplementasikan konsep Struktur Data dan Algoritma dalam pengembangan aplikasi desktop.
- Menerapkan Singly Linked List untuk menyimpan dan mengelola data destinasi wisata.
- Mengimplementasikan algoritma Merge Sort dan Binary Search dalam proses pengurutan dan pencarian data.
- Mengembangkan aplikasi dengan antarmuka grafis menggunakan Tkinter.
- Memudahkan pengguna dalam memperoleh informasi mengenai destinasi wisata di Jawa Timur.
- Mengimplementasikan pengelolaan data akun, rating, dan feedback pengguna berbasis file.

## Data Destinasi Wisata

Data yang digunakan berupa kumpulan informasi destinasi wisata di Jawa Timur yang disimpan dalam bentuk dictionary pada setiap node dalam struktur Singly Linked List.

Data mencakup berbagai kategori destinasi wisata, seperti wisata alam, pantai, gunung, air terjun, dan tempat hiburan.

Beberapa destinasi yang tersedia dalam aplikasi antara lain:

- Gunung Bromo
- Kawah Ijen
- Pantai Pulau Merah
- Museum Angkut
- Jawa Timur Park 2

### Atribut Data

| Atribut | Tipe Data | Deskripsi |
|---|---|---|
| `nama` | String | Nama destinasi wisata. |
| `deskripsi` | String | Informasi dan gambaran umum destinasi wisata. |
| `kategori` | String | Kategori destinasi wisata. |
| `daerah` | String | Daerah lokasi destinasi wisata. |
| `alamat` | String | Alamat destinasi wisata. |
| `kontak` | String | Informasi kontak destinasi wisata. |
| `jam buka-jam tutup` | String | Informasi jam operasional destinasi wisata. |
| `gambar` | String | Path file gambar destinasi wisata. |

Selain data destinasi wisata, aplikasi menggunakan data akun pengguna dalam format TXT serta data rating dan feedback dalam format JSON.

## Fitur Aplikasi

| Fitur | Deskripsi |
|---|---|
| Sign Up | Melakukan registrasi akun pengguna baru. |
| Sign In | Melakukan autentikasi pengguna untuk mengakses aplikasi. |
| Main Menu | Menampilkan daftar destinasi wisata beserta gambar dan informasi singkat. |
| Search | Mencari destinasi wisata berdasarkan awalan nama. |
| Filter by Region | Menyaring destinasi wisata berdasarkan daerah. |
| Filter by Category | Menyaring destinasi wisata berdasarkan kategori. |
| Filter by Rating | Menyaring destinasi wisata berdasarkan rating. |
| Destination Details | Menampilkan informasi lengkap mengenai destinasi wisata. |
| Rating | Memberikan penilaian terhadap destinasi wisata dengan skala 1–5 bintang. |
| Feedback | Menambahkan dan menampilkan ulasan pengguna. |
| Average Rating | Menghitung dan menampilkan rata-rata rating destinasi wisata. |

## Struktur Data dan Algoritma

### 1. Singly Linked List

Singly Linked List digunakan sebagai struktur data utama untuk menyimpan dan mengelola informasi destinasi wisata.

Setiap node menyimpan data destinasi dalam bentuk dictionary serta referensi menuju node berikutnya.

Implementasi struktur data terdiri dari dua class utama:

| Class | Fungsi |
|---|---|
| `Node` | Menyimpan data destinasi wisata dan referensi menuju node berikutnya. |
| `LinkedList` | Mengelola kumpulan node dalam struktur Singly Linked List. |

Operasi yang digunakan:

- `tambah()` — Menambahkan node destinasi wisata pada bagian akhir linked list.
- `dapatkan_semua_data()` — Melakukan traversal untuk memperoleh seluruh data destinasi wisata.

Ilustrasi struktur Singly Linked List:

```mermaid
flowchart LR
    A[Head] --> B[Node 1]
    B --> C[Node 2]
    C --> D[Node 3]
    D --> E[Node n]
    E --> F[None]
```

### 2. Merge Sort

Merge Sort digunakan untuk mengurutkan data destinasi wisata berdasarkan nama secara alfabetis sebelum proses pencarian dilakukan.

Algoritma ini menggunakan pendekatan divide and conquer dengan membagi data menjadi beberapa bagian secara rekursif, mengurutkan setiap bagian, kemudian menggabungkannya kembali menjadi data yang terurut.

Kompleksitas waktu Merge Sort adalah O(n log n).

### 3. Binary Search

Binary Search digunakan untuk mencari destinasi wisata berdasarkan awalan nama pada data yang telah diurutkan menggunakan Merge Sort.

Proses pencarian dilakukan dengan membandingkan kata kunci terhadap elemen tengah, kemudian mempersempit ruang pencarian hingga ditemukan data yang sesuai.

Setelah ditemukan kecocokan, pencarian dilanjutkan pada elemen di sebelah kiri dan kanan untuk memperoleh destinasi lain dengan awalan nama yang sama.

Kompleksitas pencarian awal adalah O(log n), dengan tambahan O(k) untuk mengumpulkan k hasil pencarian yang sesuai.

### 4. Filtering

Filtering digunakan untuk menyaring destinasi wisata berdasarkan beberapa kriteria, yaitu:

- Daerah atau lokasi destinasi wisata.
- Kategori destinasi wisata.
- Rata-rata rating pengguna yang dibulatkan.

Proses filtering dilakukan menggunakan list comprehension dan kondisi logika berdasarkan pilihan pengguna.

### Kompleksitas Algoritma

| Struktur Data atau Algoritma | Kompleksitas Waktu |
|---|---|
| Penambahan node pada akhir Linked List | O(n) |
| Traversal Linked List | O(n) |
| Merge Sort | O(n log n) |
| Binary Search | O(log n) |
| Binary Search dengan k hasil yang sesuai | O(log n + k) |
| Filtering berdasarkan daerah dan kategori | O(n) |

Proses pencarian secara keseluruhan mencakup traversal Linked List, pengurutan menggunakan Merge Sort, dan pencarian menggunakan Binary Search. Kompleksitas waktu keseluruhan didominasi oleh Merge Sort, yaitu O(n log n).

## Alur Sistem

```mermaid
flowchart TD
    A[Start] --> B[Halaman Sign In]
    B --> C{Memiliki Akun?}
    C -->|Tidak| D[Sign Up]
    D --> E[Simpan Data Akun]
    E --> B
    C -->|Ya| F[Validasi Akun]
    F --> G{Login Berhasil?}
    G -->|Tidak| B
    G -->|Ya| H[Main Menu]
    H --> I[Tampilkan Destinasi Wisata]
    H --> J[Pencarian Destinasi]
    H --> K[Filter Destinasi]
    J --> L[Merge Sort]
    L --> M[Binary Search]
    M --> N[Hasil Pencarian]
    K --> O[Hasil Filtering]
    I --> P[Detail Destinasi Wisata]
    N --> P
    O --> P
    P --> Q[Rating dan Feedback]
    Q --> R[Simpan Data JSON]
    R --> S[Perbarui Rata-rata Rating]
```

## Struktur Repository

```text
JAWiTour-SDA-Project/
│
├── JawiTour.py
├── tempat_wisata_linkedlist.py
├── acount_user.txt
├── feedback_rating.json
├── BG, FOTO WISATA-20260111T165428Z-3-001.zip
└── README.md
```

### Deskripsi File

| File | Deskripsi |
|---|---|
| `JawiTour.py` | Program utama aplikasi yang berisi implementasi GUI Tkinter, registrasi, login, Merge Sort, Binary Search, filtering, detail destinasi, rating, dan feedback. |
| `tempat_wisata_linkedlist.py` | Modul yang berisi implementasi class Node, class LinkedList, operasi linked list, serta kumpulan data destinasi wisata. |
| `acount_user.txt` | File penyimpanan lokal data akun pengguna yang digunakan dalam proses registrasi dan autentikasi. |
| `feedback_rating.json` | File penyimpanan data rating dan feedback pengguna terhadap destinasi wisata. |
| `BG, FOTO WISATA-20260111T165428Z-3-001.zip` | Arsip aset visual yang digunakan dalam pengembangan antarmuka aplikasi dan gambar destinasi wisata. |
| `README.md` | Dokumentasi proyek yang berisi deskripsi, tujuan, metode, fitur, struktur repository, serta panduan penggunaan aplikasi. |

## Cara Menjalankan Aplikasi

### 1. Clone Repository

```bash
git clone https://github.com/DivSyanKa-DivaSyandaEka/JAWiTour-SDA-Project.git
cd JAWiTour-SDA-Project
```

### 2. Instalasi Library

Pastikan Python 3 dan Tkinter telah tersedia pada perangkat.

Instal library Pillow menggunakan perintah berikut:

```bash
pip install Pillow
```

### 3. Persiapan Aset

Ekstrak file ZIP yang berisi aset visual aplikasi.

Sesuaikan path gambar pada file `JawiTour.py` dan `tempat_wisata_linkedlist.py` dengan lokasi penyimpanan aset pada perangkat.

### 4. Menjalankan Aplikasi

```bash
python JawiTour.py
```

Setelah aplikasi berhasil dijalankan, pengguna dapat melakukan registrasi melalui halaman Sign Up, kemudian melakukan Sign In untuk mengakses menu utama dan mengeksplorasi destinasi wisata.

## Referensi

- [Python Documentation](https://docs.python.org/3/)
- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [Pillow Documentation](https://pillow.readthedocs.io/)
- [Python JSON Documentation](https://docs.python.org/3/library/json.html)
- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)

## Teknologi

<picture><img alt="Python" src="https://img.shields.io/badge/Python-7895B2?style=flat&logo=python&logoColor=white"></picture>
<picture><img alt="Tkinter" src="https://img.shields.io/badge/Tkinter-91A982?style=flat&logo=python&logoColor=white"></picture>
<picture><img alt="Pillow" src="https://img.shields.io/badge/Pillow-D5A373?style=flat&logo=python&logoColor=white"></picture>
<picture><img alt="JSON" src="https://img.shields.io/badge/JSON-C5AD68?style=flat&logo=json&logoColor=white"></picture>
<picture><img alt="Linked List" src="https://img.shields.io/badge/Linked%20List-9785BA?style=flat"></picture>
<picture><img alt="Merge Sort" src="https://img.shields.io/badge/Merge%20Sort-CE8275?style=flat"></picture>
<picture><img alt="Binary Search" src="https://img.shields.io/badge/Binary%20Search-70A9A1?style=flat"></picture>
<picture><img alt="OOP" src="https://img.shields.io/badge/OOP-B78DAF?style=flat"></picture>
<picture><img alt="GitHub" src="https://img.shields.io/badge/GitHub-8C899B?style=flat&logo=github&logoColor=white"></picture>
