import csv
from pathlib import Path

DATA_DIR = Path(__file__).parent / 'data'

def baca_dataset():
    jumlah = {}
    with open(DATA_DIR / 'tourism_rating.csv', encoding='utf-8-sig', newline='') as file:
        for baris in csv.DictReader(file):
            id_tempat = baris['Place_Id']
            jumlah[id_tempat] = jumlah.get(id_tempat, 0) + 1

    data = []
    with open(DATA_DIR / 'tourism_with_id.csv', encoding='utf-8-sig', newline='') as file:
        for baris in csv.DictReader(file):
            data.append({
                'id': baris['Place_Id'],
                'nama': baris['Place_Name'],
                'kota': baris['City'],
                'kategori': baris['Category'],
                'rating': float(baris['Rating']),
                'penilaian': jumlah.get(baris['Place_Id'], 0)
            })
    return data
