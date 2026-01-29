from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import mysql.connector

def generate_rapor_pdf(nis):
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="raport_rafasya"
    )
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT s.rafasya_nama, s.rafasya_kelas,
               n.rafasya_semester, n.rafasya_tahun_ajaran
        FROM rafasya_nilai n
        JOIN rafasya_siswa s ON n.rafasya_nis = s.rafasya_nis
        WHERE s.rafasya_nis=%s
        LIMIT 1
    """, (nis,))
    siswa = cursor.fetchone()

    cursor.execute("""
        SELECT m.rafasya_nama_mapel,
               n.rafasya_nilai_akhir,
               n.rafasya_deskripsi
        FROM rafasya_nilai n
        JOIN rafasya_mapel m ON n.rafasya_id_mapel = m.rafasya_id_mapel
        WHERE n.rafasya_nis=%s
    """, (nis,))
    nilai = cursor.fetchall()

    file = f"Rapor_{nis}.pdf"
    c = canvas.Canvas(file, pagesize=A4)

    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(300, 820, "RAPOR PESERTA DIDIK")
    c.setFont("Helvetica", 10)
    c.drawCentredString(300, 800, "SEKOLAH MENENGAH KEJURUAN")

    y = 760
    c.drawString(50, y, f"Nama Siswa : {siswa['rafasya_nama']}")
    y -= 18
    c.drawString(50, y, f"NIS        : {nis}")
    y -= 18
    c.drawString(50, y, f"Kelas      : {siswa['rafasya_kelas']}")
    y -= 18
    c.drawString(50, y, f"Semester   : {siswa['rafasya_semester']}")
    y -= 18
    c.drawString(50, y, f"Tahun Ajaran : {siswa['rafasya_tahun_ajaran']}")

    y -= 40
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, y, "No")
    c.drawString(90, y, "Mata Pelajaran")
    c.drawString(330, y, "Nilai")
    c.drawString(390, y, "Predikat")
    y -= 15

    c.setFont("Helvetica", 10)
    no = 1
    for n in nilai:
        c.drawString(50, y, str(no))
        c.drawString(90, y, n['rafasya_nama_mapel'])
        c.drawString(330, y, str(n['rafasya_nilai_akhir']))
        c.drawString(390, y, n['rafasya_deskripsi'])
        y -= 15
        no += 1

    c.save()
    return file
