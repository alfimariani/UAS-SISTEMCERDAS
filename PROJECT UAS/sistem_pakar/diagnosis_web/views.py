
from django.shortcuts import render, redirect
from .models import *

from diagnosis.expert_system import forward_chaining


def home(request):
    return render(request, "diagnosis_web/home.html")


def diagnosis_form(request):
    if request.method != "POST":
        return redirect("home")

    fields = [
        "Hours_Studied",
        "Attendance",
        "Previous_Scores",
        "Sleep_Hours",
        "Tutoring_Sessions",
        "Parental_Involvement",
        "Access_to_Resources",
        "Motivation_Level",
        "Extracurricular_Activities",
        "Internet_Access",
    ]

    data = {
        field: request.POST.get(field, "").strip()
        for field in fields
    }

    # Periksa apakah seluruh input sudah diisi
    if any(value == "" for value in data.values()):
        return render(
            request,
            "diagnosis_web/home.html",
            {"error": "Semua data diagnosis wajib diisi."}
        )

    try:
        # Validasi rentang angka
        ranges = {
            "Hours_Studied": (1, 44),
            "Attendance": (60, 100),
            "Previous_Scores": (50, 100),
            "Sleep_Hours": (4, 10),
            "Tutoring_Sessions": (0, 8),
        }

        for field, (minimum, maximum) in ranges.items():
            value = float(data[field])
            if not minimum <= value <= maximum:
                raise ValueError(
                    f"{field} harus antara {minimum} dan {maximum}."
                )

        # Validasi pilihan kategori
        choices = {
            "Parental_Involvement": ["Low", "Medium", "High"],
            "Access_to_Resources": ["Low", "Medium", "High"],
            "Motivation_Level": ["Low", "Medium", "High"],
            "Extracurricular_Activities": ["Yes", "No"],
            "Internet_Access": ["Yes", "No"],
        }

        for field, allowed in choices.items():
            if data[field] not in allowed:
                raise ValueError(f"Pilihan {field} tidak valid.")

    except ValueError as error:
        return render(
            request,
            "diagnosis_web/home.html",
            {"error": str(error)}
        )

    hasil = forward_chaining(data)

    return render(
        request,
        "diagnosis_web/result.html",
        {
            "hasil": hasil,
            "data_siswa": data,
        }
    )
