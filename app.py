from flask import Flask, render_template, request, redirect, url_for
from dataset import baca_dataset
from merge_sort import benchmark

app = Flask(__name__, template_folder='views')
data = baca_dataset()


pengujian = None


@app.route('/')
def index():
    kata = request.args.get('search', '').strip()
    hasil = [item for item in data if kata.lower() in item['nama'].lower() or kata.lower() in item['kota'].lower()]
    return render_template('home.html', jumlah=len(data), hasil=hasil, kata=kata, pengujian=pengujian)


@app.route('/algoritma')
def algoritma():
    return render_template('algorithm.html', pengujian=pengujian)


@app.route('/konfigurasi')
def konfigurasi():
    metode = request.args.get('metode', 'keduanya')
    if metode not in ['iteratif', 'rekursif', 'keduanya']:
        metode = 'keduanya'
    n = request.args.get('n', type=int)
    kolom = request.args.get('kolom', 'rating')
    urutan = request.args.get('urutan', 'desc')
    if konfigurasi_valid(n, kolom, urutan, metode):
        return render_template('config.html', metode=metode, jumlah=len(data), error='',
                            n=n, kolom=kolom, urutan=urutan, pengujian=pengujian)
    return render_template('config.html', metode=metode, jumlah=len(data), error='', pengujian=pengujian)


def konfigurasi_valid(n, kolom, urutan, metode):
    return (n is not None and 1 <= n <= len(data)
            and kolom in ['rating', 'penilaian']
            and urutan in ['asc', 'desc']
            and metode in ['iteratif', 'rekursif', 'keduanya'])


@app.route('/hasil', methods=['GET', 'POST'])
def hasil():
    global pengujian
    if request.method == 'POST':
        n = request.form.get('n', type=int)
        kolom = request.form.get('kolom')
        urutan = request.form.get('urutan')
        metode = request.form.get('metode')
        if not konfigurasi_valid(n, kolom, urutan, metode):
            return render_template('config.html', metode='keduanya', jumlah=len(data),
                                error='Silakan pilih konfigurasi yang valid.', pengujian=pengujian), 400

        ukuran = [x for x in [1, 10, 25, 50, 100, 200, 300] if x < n]
        ukuran.append(n)
        tabel = []
        for jumlah in ukuran:
            tabel.append(benchmark(data[:jumlah], kolom, urutan))
        terakhir = tabel[-1]
        pengujian = {'n': n, 'kolom': kolom, 'urutan': urutan, 'metode': metode,
                    'tabel': tabel, 'valid': all(b['valid'] for b in tabel)}
        return redirect(url_for('hasil'))

    if pengujian is None:
        return render_template('results.html', pengujian=pengujian)
    terakhir = pengujian['tabel'][-1]
    metode = pengujian['metode']
    hasil_urut = terakhir['hasil_rekursif'] if metode == 'rekursif' else terakhir['hasil_iteratif']
    return render_template('results.html', n=pengujian['n'], kolom=pengujian['kolom'],
                        urutan=pengujian['urutan'], metode=metode, hasil=hasil_urut,
                        waktu_iteratif=terakhir['iteratif'], waktu_rekursif=terakhir['rekursif'],
                        jumlah_iteratif=terakhir['jumlah_iteratif'], jumlah_rekursif=terakhir['jumlah_rekursif'],
                        identik=terakhir['valid'], pengujian=pengujian)


@app.route('/analisis')
def analisis():
    if pengujian is None:
        return render_template('analysis.html', pengujian=pengujian)
    n = pengujian['n']
    tabel = pengujian['tabel']
    maksimum = max(max(baris['iteratif'], baris['rekursif']) for baris in tabel) or 1
    for baris in tabel:
        baris['x'] = 85 + baris['n'] / n * 630
        baris['y_iteratif'] = 295 - baris['iteratif'] / maksimum * 235
        baris['y_rekursif'] = 295 - baris['rekursif'] / maksimum * 235
    return render_template('analysis.html', tabel=tabel, maksimum=maksimum, n=n,
                        kolom=pengujian['kolom'], urutan=pengujian['urutan'],
                        metode=pengujian['metode'], jumlah=len(data), pengujian=pengujian)


if __name__ == '__main__':
    app.run()
