
CREATE DATABASE IF NOT EXISTS raport_rafasya;
USE raport_rafasya;


CREATE TABLE rafasya_siswa (
    rafasya_nis INT PRIMARY KEY,
    rafasya_nama VARCHAR(100) NOT NULL,
    rafasya_kelas VARCHAR(20) NOT NULL
);


CREATE TABLE rafasya_mapel (
    rafasya_id_mapel INT AUTO_INCREMENT PRIMARY KEY,
    rafasya_nama_mapel VARCHAR(100) NOT NULL
);


CREATE TABLE rafasya_nilai (
    rafasya_id_nilai INT AUTO_INCREMENT PRIMARY KEY,
    rafasya_nis INT NOT NULL,
    rafasya_id_mapel INT NOT NULL,

    rafasya_nilai_tugas INT NOT NULL,
    rafasya_nilai_uts INT NOT NULL,
    rafasya_nilai_uas INT NOT NULL,
    rafasya_nilai_akhir INT NOT NULL,
    rafasya_deskripsi VARCHAR(50) NOT NULL,

    rafasya_semester VARCHAR(10) NOT NULL,
    rafasya_tahun_ajaran VARCHAR(15) NOT NULL,

    CONSTRAINT fk_nilai_siswa
        FOREIGN KEY (rafasya_nis)
        REFERENCES rafasya_siswa (rafasya_nis)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT fk_nilai_mapel
        FOREIGN KEY (rafasya_id_mapel)
        REFERENCES rafasya_mapel (rafasya_id_mapel)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


INSERT INTO rafasya_siswa VALUES
(10243310, 'Rafasya', 'XI RPL B'),
(10243311, 'Tohir', 'XI RPL B');

INSERT INTO rafasya_mapel (rafasya_nama_mapel) VALUES
('Matematika'),
('Bahasa Jepang'),
('Bahasa Indonesia'),
('Bahasa Indonesia'),
('Produktif RPL');
