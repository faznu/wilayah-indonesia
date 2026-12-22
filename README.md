# Data wilayah Indonesia (provinsi, kabupaten/kota, kecamatan, desa/kelurahan)

Data ini dipakai Printing Suite untuk alamat customer: kolom alamat di Aplikasi CS melengkapi
provinsi, kabupaten/kota, dan kecamatan dengan Tab, editor alamat memilih desa/kelurahan, dan
server memeriksa kode wilayah yang disimpan.

## Sumber

- **idn-area-data 4.0.1** oleh Fityan, <https://github.com/fityannugroho/idn-area-data>
  (paket npm `idn-area-data`), yang menyusun data dari sumber resmi pemerintah.
- Data sumber berlisensi **Open Database License (ODbL) 1.0**; teksnya di [LICENSE.md](LICENSE.md).

## Lisensi data olahan

`kecamatan.json` dan `kelurahan.json` adalah basis data turunan (*Derivative Database*) dari
idn-area-data dan dibagikan dengan lisensi yang sama, **ODbL 1.0** ([LICENSE.md](LICENSE.md)).
Siapa pun boleh memakai, membagikan, dan mengubahnya dengan syarat ODbL: menyebut sumbernya,
membagikan turunannya dengan ODbL, dan tidak menutup aksesnya dengan pembatasan teknis.

Kode program Printing Suite bukan bagian dari basis data ini dan tidak ikut lisensi ODbL.

## Yang diubah dari data sumber

1. Hanya provinsi, kabupaten/kota, kecamatan, dan desa/kelurahan yang diambil; data pulau tidak.
2. Setiap kabupaten/kota mendapat nama pendek tanpa awalan "Kabupaten", "Kota", atau
   "... Administrasi". Bila satu provinsi punya kabupaten dan kota bernama sama, nama pendeknya
   tetap dibedakan: "Kab. Malang" dan "Kota Malang".
3. Bentuk berkas diringkas:
   - `kecamatan.json`: `p` = `[kode, nama]` provinsi; `r` = `[indeks provinsi, kode, nama, nama pendek]`
     kabupaten/kota; `d` = `[indeks kabupaten/kota, kode, nama]` kecamatan.
   - `kelurahan.json`: `v[i]` = desa/kelurahan kecamatan `d[i]`, masing-masing `"NNNN Nama"`;
     kode lengkapnya kode kecamatan + `.` + `NNNN` (awalan `1` kelurahan, `2` desa).

Nama dan kode wilayah tidak diubah.

## Membuat ulang

```sh
npm pack idn-area-data@4.0.1
tar xzf idn-area-data-4.0.1.tgz
python build.py package/data
```

`build.py` (skrip pembuat berkas ini) ada di folder yang sama.
