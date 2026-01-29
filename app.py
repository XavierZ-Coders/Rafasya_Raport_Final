from flask import Flask, render_template, request, redirect, send_file
import mysql.connector
from rapor_pdf import generate_rapor_pdf

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="raport_rafasya"
)

@app.route('/')
def index():
    nama = request.args.get('nama')

    cursor = db.cursor(dictionary=True)

    query = """
        SELECT 
            n.rafasya_id_nilai,
            s.rafasya_nis,
            s.rafasya_nama,
            s.rafasya_kelas,
            m.rafasya_nama_mapel,
            n.rafasya_nilai_tugas,
            n.rafasya_nilai_uts,
            n.rafasya_nilai_uas,
            n.rafasya_nilai_akhir,
            n.rafasya_deskripsi,
            n.rafasya_semester,
            n.rafasya_tahun_ajaran
        FROM rafasya_nilai n
        JOIN rafasya_siswa s ON n.rafasya_nis = s.rafasya_nis
        JOIN rafasya_mapel m ON n.rafasya_id_mapel = m.rafasya_id_mapel
    """

    params = ()
    if nama:
        query += " WHERE s.rafasya_nama LIKE %s"
        params = (f"%{nama}%",)

    cursor.execute(query, params)
    data = cursor.fetchall()

    cursor.execute("SELECT * FROM rafasya_siswa")
    siswa = cursor.fetchall()

    cursor.execute("SELECT * FROM rafasya_mapel")
    mapel = cursor.fetchall()

    return render_template(
        'index.html',
        data=data,
        siswa=siswa,
        mapel=mapel
    )

@app.route('/tambah', methods=['POST'])
def tambah():
    nis = request.form['nis']
    id_mapel = request.form['id_mapel']
    semester = request.form['semester']
    tahun = request.form['tahun']
    tugas = int(request.form['tugas'])
    uts = int(request.form['uts'])
    uas = int(request.form['uas'])

    nilai_akhir = int((tugas * 0.3) + (uts * 0.3) + (uas * 0.4))

    if nilai_akhir >= 90:
        deskripsi = "Sangat Baik"
    elif nilai_akhir >= 80:
        deskripsi = "Baik"
    else:
        deskripsi = "Kurang Baik"

    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO rafasya_nilai
        (rafasya_nis, rafasya_id_mapel,
         rafasya_nilai_tugas, rafasya_nilai_uts, rafasya_nilai_uas,
         rafasya_nilai_akhir, rafasya_deskripsi,
         rafasya_semester, rafasya_tahun_ajaran)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (nis, id_mapel, tugas, uts, uas, nilai_akhir, deskripsi, semester, tahun))
    db.commit()

    return redirect('/')

@app.route('/edit/<id>')
def edit(id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM rafasya_nilai WHERE rafasya_id_nilai=%s", (id,))
    data = cursor.fetchone()
    return render_template('edit.html', data=data)

@app.route('/update', methods=['POST'])
def update():
    id_nilai = request.form['id_nilai']
    tugas = int(request.form['tugas'])
    uts = int(request.form['uts'])
    uas = int(request.form['uas'])

    nilai_akhir = int((tugas * 0.3) + (uts * 0.3) + (uas * 0.4))

    if nilai_akhir >= 90:
        deskripsi = "Sangat Baik"
    elif nilai_akhir >= 80:
        deskripsi = "Baik"
    else:
        deskripsi = "Kurang Baik"

    cursor = db.cursor()
    cursor.execute("""
        UPDATE rafasya_nilai SET
        rafasya_nilai_tugas=%s,
        rafasya_nilai_uts=%s,
        rafasya_nilai_uas=%s,
        rafasya_nilai_akhir=%s,
        rafasya_deskripsi=%s
        WHERE rafasya_id_nilai=%s
    """, (tugas, uts, uas, nilai_akhir, deskripsi, id_nilai))
    db.commit()

    return redirect('/')

@app.route('/hapus/<id>', methods=['POST'])
def hapus(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM rafasya_nilai WHERE rafasya_id_nilai=%s", (id,))
    db.commit()
    return redirect('/')

@app.route('/rapor/<nis>')
def rapor(nis):
    file = generate_rapor_pdf(nis)
    return send_file(file, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
