import unittest
from dataset import baca_dataset
from merge_sort import merge_sort_iteratif, merge_sort_rekursif, hitung_perbandingan, benchmark

class TestMergeSort(unittest.TestCase):
    def test_dataset(self):
        data = baca_dataset()
        self.assertEqual(len(data), 437)
        for n in [0, 1, 2, 7, 50, 437]:
            for kolom in ['rating', 'penilaian']:
                for urutan in ['asc', 'desc']:
                    input_data = data[:n]
                    expected = sorted(input_data, key=lambda item: item[kolom], reverse=urutan == 'desc')
                    for fungsi in [merge_sort_iteratif, merge_sort_rekursif]:
                        self.assertEqual(fungsi(input_data, kolom, urutan), expected)

    def test_perbandingan(self):
        for fungsi in [merge_sort_iteratif, merge_sort_rekursif]:
            for nilai, jumlah in [([], 0), ([1], 0), ([2, 1], 1), ([1, 2, 3, 4], 4), ([1, 3, 2, 4], 5)]:
                data = [{'rating': x} for x in nilai]
                hasil, hitung = hitung_perbandingan(fungsi, data, 'rating', 'asc')
                self.assertEqual(hitung, jumlah)
                self.assertEqual([x['rating'] for x in hasil], sorted(nilai))

    def test_benchmark(self):
        data = baca_dataset()
        for n in [1, 7, 437]:
            for kolom in ['rating', 'penilaian']:
                for urutan in ['asc', 'desc']:
                    hasil = benchmark(data[:n], kolom, urutan)
                    self.assertTrue(hasil['valid'])
                    self.assertEqual(hasil['n'], n)
                    self.assertGreaterEqual(hasil['iteratif'], 0)
                    self.assertGreaterEqual(hasil['rekursif'], 0)

if __name__ == '__main__':
    unittest.main()
