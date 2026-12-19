from time import perf_counter

ULANGAN = 20


def merge(kiri, kanan, kolom, urutan, penghitung=None):
    hasil = []
    i = 0
    j = 0
    while i < len(kiri) and j < len(kanan):
        if penghitung is not None:
            penghitung[0] += 1
        if urutan == 'asc':
            ambil_kiri = kiri[i][kolom] <= kanan[j][kolom]
        else:
            ambil_kiri = kiri[i][kolom] >= kanan[j][kolom]
        if ambil_kiri:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


def merge_sort_rekursif(data, kolom, urutan, penghitung=None):
    if len(data) <= 1:
        return data[:]
    tengah = len(data) // 2
    kiri = merge_sort_rekursif(data[:tengah], kolom, urutan, penghitung)
    kanan = merge_sort_rekursif(data[tengah:], kolom, urutan, penghitung)
    return merge(kiri, kanan, kolom, urutan, penghitung)


def merge_sort_iteratif(data, kolom, urutan, penghitung=None):
    hasil = data[:]
    lebar = 1
    while lebar < len(hasil):
        for awal in range(0, len(hasil), 2 * lebar):
            tengah = min(awal + lebar, len(hasil))
            akhir = min(awal + 2 * lebar, len(hasil))
            kiri = hasil[awal:tengah]
            kanan = hasil[tengah:akhir]
            hasil[awal:akhir] = merge(kiri, kanan, kolom, urutan, penghitung)
        lebar *= 2
    return hasil


def hitung_perbandingan(algoritma, data, kolom, urutan):

    penghitung = [0]
    hasil = algoritma(data, kolom, urutan, penghitung)
    return hasil, penghitung[0]


def benchmark(data, kolom, urutan):

    for i in range(3):
        merge_sort_iteratif(data, kolom, urutan)
        merge_sort_rekursif(data, kolom, urutan)

    total_iteratif = 0
    total_rekursif = 0
    for i in range(ULANGAN):

        if i % 2 == 0:
            mulai = perf_counter()
            merge_sort_iteratif(data, kolom, urutan)
            total_iteratif += perf_counter() - mulai
            mulai = perf_counter()
            merge_sort_rekursif(data, kolom, urutan)
            total_rekursif += perf_counter() - mulai
        else:
            mulai = perf_counter()
            merge_sort_rekursif(data, kolom, urutan)
            total_rekursif += perf_counter() - mulai
            mulai = perf_counter()
            merge_sort_iteratif(data, kolom, urutan)
            total_iteratif += perf_counter() - mulai

    hasil_iteratif, jumlah_iteratif = hitung_perbandingan(merge_sort_iteratif, data, kolom, urutan)
    hasil_rekursif, jumlah_rekursif = hitung_perbandingan(merge_sort_rekursif, data, kolom, urutan)

    referensi = sorted(data, key=lambda item: item[kolom], reverse=urutan == 'desc')
    return {
        'n': len(data),
        'iteratif': total_iteratif * 1000 / ULANGAN,
        'rekursif': total_rekursif * 1000 / ULANGAN,
        'jumlah_iteratif': jumlah_iteratif,
        'jumlah_rekursif': jumlah_rekursif,
        'valid': hasil_iteratif == referensi and hasil_rekursif == referensi,
        'hasil_iteratif': hasil_iteratif,
        'hasil_rekursif': hasil_rekursif
    }
