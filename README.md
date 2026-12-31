# Save Our Sunday

## ▶ [Mainkan di browser](https://retrofrog.github.io/save-our-sunday/)

Game ini gratis dan dapat dimainkan di komputer atau ponsel tanpa pendaftaran dan pemasangan.

[![Layar judul: klik untuk bermain](docs/title.png)](https://retrofrog.github.io/save-our-sunday/)

Save Our Sunday adalah game *roguelike survivor* untuk satu pemain. Dudu si beruang dan Bubu si panda ingin beristirahat pada hari Minggu, tetapi cucian, laporan, dan revisi datang menyerang. Bertahanlah selama 8 menit di kantor, kota, atau hutan, lalu kalahkan Si Senin. Permainan ini sengaja dibuat sulit, dan musuh terus bertambah kuat sampai akhir.

## Menjalankan game di komputer sendiri

Unduh atau clone repo ini, lalu buka `index.html` di Chrome, Edge, atau Firefox. Kamu tidak perlu memasang apa pun, tetapi folder `assets` harus berada di tempat yang sama dengan `index.html`. Di ponsel dan tablet, game ini dimainkan dengan layar sentuh.

## Kontrol

| Aksi | Tombol |
|---|---|
| Berjalan | WASD atau tombol panah |
| Berguling | F atau / |
| Peluk | Spasi atau Enter |
| Ganti karakter | Q |
| Pilih kartu | 1, 2, 3 |
| Jeda | Esc |
| Matikan suara | M |

**Di ponsel atau tablet:** geser jari untuk berjalan dan ketuk layar untuk berguling. Miringkan ponsel agar tampilan lebih luas.

## Menyimpan permainan

Permainan tersimpan otomatis di browser. Jika halaman ditutup di tengah permainan, pilih **Lanjutkan** di menu utama. Untuk memindahkan koin, kostum, dan kemajuan lain ke perangkat lain, gunakan kode di menu **Cadangan**.

## Isi permainan

- **11 serangan dan 11 perlengkapan.** Kartu langka menaikkan 2 level, dan kartu sangat langka menaikkan 3 level.
- **Serangan awal yang dapat dipilih.** Bubu memiliki 4 pilihan dan Dudu memiliki 5 pilihan. Sebagian terbuka setelah kamu menaikkannya ke level 5.
- **6 gabungan serangan dan 13 rahasia.**
- **5 bonus:** magnet, kentongan, es teh manis, sambal pedas, dan payung.
- **9 pusaka.** Kamu dapat memilih satu dari tiga pusaka setiap kali mengalahkan bos.
- **4 lokasi:** kantor, kota, hutan pinus, dan hutan tropis.
- **15 jenis musuh** dan 4 jenis musuh khusus: berperisai, cepat, membelah, dan peledak.
- **7 lagu.** Setiap lokasi memiliki musik sendiri, dan musiknya berubah saat bos datang. Volume musik dan efek suara dapat diatur terpisah.
- **7 bos.** Setiap bos menjadi lebih kuat saat nyawanya tinggal setengah. Pertarungan melawan Si Senin memiliki 3 babak.

## Kostum yang dapat dibuka

| Kostum | Cara membukanya |
|---|---|
| Pesta piyama | Kalahkan Si Senin satu kali |
| Lebah dan madu | Kalahkan 10 bos |
| Pahlawan bintang | Temukan 6 rahasia |

## Aplikasi Windows (opsional, sedang ditunda)

Saat ini versi browser lebih diutamakan. Aplikasi Windows mungkin belum memuat perubahan terbaru.

1. Buka [rilis terbaru](../../releases/latest).
2. Unduh `SaveOurSunday-<versi>-portable.exe`, lalu klik dua kali. Aplikasi akan langsung terbuka tanpa pemasangan.

Berkas ini belum memiliki tanda tangan digital, sehingga Windows SmartScreen mungkin memberi peringatan saat pertama kali dibuka. Pilih **More info**, lalu **Run anyway**. Aplikasi ini membutuhkan Windows 10 64-bit atau yang lebih baru dan dapat berjalan tanpa internet.

## Mengembangkan game

Kode game ada di `index.html`. Ubah file itu, lalu muat ulang browser untuk melihat hasilnya.

Dudu dan Bubu dibuat di Blender. Model, kostum, dan animasinya ada di `blender/heroes.py`, dan file `.blend` di folder yang sama bisa langsung dibuka. Untuk merender ulang satu kostum:

```
blender -b --factory-startup -P blender/heroes.py -- frames sheet bubu:berry
```

Perabot kantor dan benda di kota ada di `blender/props.py`. Semua musuh dan bos beserta animasinya ada di `blender/enemies.py`. Senjata dan barang yang jatuh ada di `blender/weapons.py`. Setelah semuanya dirender (kostum memakai mode `sheet` dan `portrait`), jalankan `scripts/pack_heroes.py` untuk membuat gambar di `assets`.

Perintah di bawah ini hanya untuk aplikasi Windows.

```
npm install
npm start              # menjalankan aplikasi desktop
npm run build:win      # .exe portabel di dist/
npm run build:installer  # installer, hanya di Windows
```

`scripts/prepare.js` menyalin game dan folder `assets` ke `desktop/app` dan mengganti font online dengan font bawaan.

## Kredit

Game ini memakai font Grandstander dengan lisensi SIL Open Font License. Lihat `desktop/fonts/OFL.txt`.
