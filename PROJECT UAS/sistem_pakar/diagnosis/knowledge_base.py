
def to_number(value):
    try:
        if value is None or value == "":
            return None
        return float(value)
    except (ValueError, TypeError):
        return None


def categorize(data):
    jam = to_number(data.get("Hours_Studied"))
    hadir = to_number(data.get("Attendance"))
    nilai = to_number(data.get("Previous_Scores"))
    tidur = to_number(data.get("Sleep_Hours"))
    bimbingan = to_number(data.get("Tutoring_Sessions"))

    facts = {
        "jam_belajar": (
            "Rendah" if jam is not None and jam <= 16
            else "Sedang" if jam is not None and jam <= 24
            else "Tinggi" if jam is not None
            else "Tidak diketahui"
        ),

        "kehadiran": (
            "Rendah" if hadir is not None and hadir <= 70
            else "Sedang" if hadir is not None and hadir <= 90
            else "Tinggi" if hadir is not None
            else "Tidak diketahui"
        ),

        "nilai_sebelumnya": (
            "Rendah" if nilai is not None and nilai <= 63
            else "Sedang" if nilai is not None and nilai <= 88
            else "Tinggi" if nilai is not None
            else "Tidak diketahui"
        ),

        "tidur": (
            "Kurang" if tidur is not None and tidur <= 5
            else "Cukup" if tidur is not None and tidur <= 8
            else "Tinggi" if tidur is not None
            else "Tidak diketahui"
        ),

        "motivasi": data.get("Motivation_Level", ""),
        "akses_sumber_belajar": data.get("Access_to_Resources", ""),
        "keterlibatan_orang_tua": data.get("Parental_Involvement", ""),
        "internet": data.get("Internet_Access", ""),

        "bimbingan": (
            "Tidak ada" if bimbingan == 0
            else "Terbatas" if bimbingan == 1
            else "Rutin" if bimbingan is not None
            else "Tidak diketahui"
        ),

        "aktivitas_ekstrakurikuler":
            data.get("Extracurricular_Activities", "")
    }

    return facts


RISK_RULES = [
    {
        "code": "R01",
        "description": "Waktu belajar perlu ditingkatkan",
        "condition": lambda f: f["jam_belajar"] == "Rendah",
        "result": "Jam belajar siswa tergolong rendah",
        "recommendation": "Buat jadwal belajar rutin dan realistis."
    },
    {
        "code": "R02",
        "description": "Kehadiran perlu ditingkatkan",
        "condition": lambda f: f["kehadiran"] == "Rendah",
        "result": "Persentase kehadiran siswa tergolong rendah",
        "recommendation": "Tingkatkan konsistensi kehadiran di sekolah."
    },
    {
        "code": "R03",
        "description": "Perlu penguatan pemahaman akademik",
        "condition": lambda f: f["nilai_sebelumnya"] == "Rendah",
        "result": "Nilai ujian sebelumnya tergolong rendah",
        "recommendation": "Ulangi materi yang belum dipahami dan lakukan latihan soal."
    },
    {
        "code": "R04",
        "description": "Pola istirahat perlu diperbaiki",
        "condition": lambda f: f["tidur"] == "Kurang",
        "result": "Durasi tidur siswa tergolong kurang",
        "recommendation": "Atur waktu belajar dan istirahat secara seimbang."
    },
    {
        "code": "R05",
        "description": "Motivasi belajar perlu ditingkatkan",
        "condition": lambda f: f["motivasi"] == "Low",
        "result": "Tingkat motivasi belajar siswa rendah",
        "recommendation": "Tetapkan target belajar kecil dan evaluasi kemajuannya."
    },
    {
        "code": "R06",
        "description": "Akses sumber belajar terbatas",
        "condition": lambda f: f["akses_sumber_belajar"] == "Low",
        "result": "Akses siswa terhadap sumber belajar rendah",
        "recommendation": "Manfaatkan perpustakaan dan materi belajar alternatif."
    },
    {
        "code": "R07",
        "description": "Dukungan keluarga perlu ditingkatkan",
        "condition": lambda f: f["keterlibatan_orang_tua"] == "Low",
        "result": "Keterlibatan orang tua tergolong rendah",
        "recommendation": "Bangun komunikasi antara siswa, orang tua, dan guru."
    },
    {
        "code": "R10",
        "description": "Akses informasi belajar terbatas",
        "condition": lambda f: f["internet"] == "No",
        "result": "Siswa tidak memiliki akses internet",
        "recommendation": "Gunakan buku, perpustakaan, atau materi belajar offline."
    }
]


SUPPORT_RULES = [
    {
        "code": "R11",
        "description": "Membutuhkan pendampingan belajar",
        "condition": lambda f: (
            f["bimbingan"] == "Tidak ada"
            and f["nilai_sebelumnya"] == "Rendah"
        ),
        "result": "Siswa membutuhkan pendampingan belajar tambahan",
        "recommendation": "Pertimbangkan mengikuti bimbingan atau belajar kelompok."
    }
]
