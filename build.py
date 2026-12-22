"""Membuat kecamatan.json dan kelurahan.json dari CSV idn-area-data (data ODbL 1.0).

Pakai:  python build.py <folder data idn-area-data> [folder keluaran]
Contoh: npm pack idn-area-data@4.0.1 && tar xzf idn-area-data-4.0.1.tgz && python build.py package/data

Perubahan terhadap data sumber (lihat README.md):
- hanya provinsi, kabupaten/kota, kecamatan, dan desa/kelurahan (pulau tidak dipakai);
- nama pendek kabupaten/kota tanpa awalan "Kabupaten"/"Kota"/"... Administrasi", kecuali satu provinsi
  punya keduanya (mis. "Kota Malang" dan "Kab. Malang");
- kode desa/kelurahan disimpan sebagai 4 angka terakhirnya di bawah kecamatannya.
"""
import csv
import json
import sys
from pathlib import Path

SOURCE = 'idn-area-data 4.0.1'


def rows(folder: Path, name: str) -> list[dict[str, str]]:
    with open(folder / name, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def short_name(name: str) -> tuple[str, str]:
    for prefix in ('Kabupaten Administrasi ', 'Kota Administrasi ', 'Kabupaten ', 'Kota '):
        if name.startswith(prefix):
            return name[len(prefix):], ('kota' if prefix.startswith('Kota') else 'kab')
    return name, 'kab'


def build(src: Path, out: Path) -> None:
    provinces = rows(src, 'provinces.csv')
    regencies = rows(src, 'regencies.csv')
    districts = rows(src, 'districts.csv')
    villages = rows(src, 'villages.csv')

    p_index = {p['code']: i for i, p in enumerate(provinces)}
    same = {}
    for r in regencies:
        base, _ = short_name(r['name'])
        same.setdefault((r['province_code'], base), []).append(r['code'])
    r_index, regs = {}, []
    for r in regencies:
        base, kind = short_name(r['name'])
        shown = base if len(same[(r['province_code'], base)]) == 1 else ('Kota ' if kind == 'kota' else 'Kab. ') + base
        r_index[r['code']] = len(regs)
        regs.append([p_index[r['province_code']], r['code'], r['name'], shown])
    d_index, dists = {}, []
    for d in districts:
        d_index[d['code']] = len(dists)
        dists.append([r_index[d['regency_code']], d['code'], d['name']])
    vill = [[] for _ in dists]
    for v in villages:
        code, district = v['code'], v['district_code']
        suffix = code[len(district) + 1:]
        assert code.startswith(district + '.') and len(suffix) == 4 and suffix.isdigit(), code
        vill[d_index[district]].append(f"{suffix} {v['name']}")

    head = {
        'source': SOURCE,
        'license': 'ODbL-1.0',
        'note': 'Diolah dari idn-area-data (https://github.com/fityannugroho/idn-area-data); lihat README.md dan LICENSE.md.',
    }
    kec = {**head, 'p': [[p['code'], p['name']] for p in provinces], 'r': regs, 'd': dists}
    kel = {**head, 'v': vill}
    for name, data in (('kecamatan.json', kec), ('kelurahan.json', kel)):
        text = json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n'
        (out / name).write_text(text, encoding='utf-8')
        print(name, len(text.encode()), 'byte')
    print(len(provinces), 'provinsi,', len(regs), 'kab/kota,', len(dists), 'kecamatan,', len(villages), 'desa/kelurahan')


if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).parent)
