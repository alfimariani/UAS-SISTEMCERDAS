
from diagnosis.expert_system import forward_chaining


# Contoh data siswa untuk pengujian
data_siswa = {
    "Hours_Studied": 10,
    "Attendance": 65,
    "Previous_Scores": 55,
    "Sleep_Hours": 5,
    "Motivation_Level": "Low",
    "Access_to_Resources": "Low",
    "Parental_Involvement": "Low",
    "Teacher_Quality": "Medium",
    "Peer_Influence": "Negative",
    "Internet_Access": "No",
    "Tutoring_Sessions": 0,
    "Physical_Activity": 1,
    "Extracurricular_Activities": "No",
    "Family_Income": "Low",
    "Distance_from_Home": "Far",
    "Parental_Education_Level": "High School",
    "Learning_Disabilities": "No"
}


# Menjalankan Forward Chaining
hasil = forward_chaining(data_siswa)


print("=== HASIL SISTEM PAKAR ===")
print("Jumlah indikator risiko:", hasil["risk_count"])
print("Tingkat risiko:", hasil["risk_level"])
print("Kesimpulan:", hasil["conclusion"])

print("\n=== ATURAN YANG AKTIF ===")

for rule in hasil["activated_rules"]:
    print(rule["kode"], "-", rule["kesimpulan"])

print("\n=== REKOMENDASI ===")

for nomor, rekomendasi in enumerate(
    hasil["recommendations"], start=1
):
    print(f"{nomor}. {rekomendasi}")
