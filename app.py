from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = "perpus.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS barang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_produk TEXT NOT NULL,
            harga REAL NOT NULL,
            stok INTEGER NOT NULL,
            deskripsi TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()


@app.route('/')
def index():
    conn = get_db_connection()
    barang = conn.execute("SELECT * FROM barang").fetchall()
    conn.close()
    return render_template('index.html', barang=barang)


@app.route('/add', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        nama_produk = request.form['nama_produk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']

        conn = get_db_connection()
        conn.execute("INSERT INTO barang (nama_produk, harga, stok, deskripsi) VALUES (?, ?, ?, ?)",
                     (nama_produk, harga, stok, deskripsi))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/edit/<int:id>', methods=('GET', 'POST'))
def edit(id):
    conn = get_db_connection()
    barang = conn.execute("SELECT * FROM barang WHERE id = ?", (id,)).fetchone()

    if request.method == 'POST':
        nama_produk = request.form['nama_produk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']

        conn.execute("UPDATE barang SET nama_produk=?, harga=?, stok=?, deskripsi=? WHERE id=?",
                     (nama_produk, harga, stok, deskripsi, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', barang=barang)


@app.route('/hapus/<int:id>')
def hapus(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM barang WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)