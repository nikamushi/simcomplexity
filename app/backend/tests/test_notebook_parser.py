import json

import pytest

from app.analysis.notebook_parser import NotebookParseError, parse_notebook


def notebook(*markdown_cells: str, code_cells: tuple[str, ...] = ()) -> bytes:
    cells = [
        {"cell_type": "markdown", "metadata": {}, "source": cell}
        for cell in markdown_cells
    ]
    cells += [
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": cell,
        }
        for cell in code_cells
    ]
    return json.dumps(
        {
            "cells": cells,
            "metadata": {},
            "nbformat": 4,
            "nbformat_minor": 5,
        }
    ).encode("utf-8")


def test_extracts_identity_type_and_answers_from_markdown():
    data = notebook(
        "Nama: Siti Aminah\nNIM: 2511102441008\nKelas: A1",
        "TIPE SOAL: A1",
        "(1A) Jawaban: Langkah pertama adalah inisialisasi.",
        "(2A) Jawaban: **Kompleksitas** waktu O(n).",
        "(3A) Jawaban: Lihat grafik di bawah.",
    )

    parsed = parse_notebook(data, "A1_2511102441008_Siti.IPYNB")

    assert parsed.nim == "2511102441008"
    assert parsed.tipe == "A1"
    assert parsed.answers["Q1"] == "Langkah pertama adalah inisialisasi."
    assert parsed.answers["Q2"] == "Kompleksitas waktu O(n)."
    assert parsed.answers["Q3"] == "Lihat grafik di bawah."
    assert parsed.issues == []


def test_falls_back_to_filename_for_nim_and_type():
    data = notebook("Tanpa identitas di isi notebook.")

    parsed = parse_notebook(data, "A2_2511102441290_MohWildan.ipynb")

    assert parsed.nim == "2511102441290"
    assert parsed.tipe == "A2"


def test_reports_missing_nim_and_type():
    parsed = parse_notebook(notebook("Tidak ada identitas."), "catatan.ipynb")

    assert parsed.nim is None
    assert parsed.tipe is None
    assert any("NIM" in issue for issue in parsed.issues)
    assert any("Tipe soal" in issue for issue in parsed.issues)


def test_reports_empty_answers_without_dropping_other_questions():
    data = notebook(
        "Nama: Budi\nNIM: 2511102441202\nKelas: A2",
        "TIPE SOAL: A2",
        "(1A) Jawaban: Jawaban pertama.",
        "(2A) Jawaban:",
        "(3A) Jawaban: Jawaban ketiga.",
    )

    parsed = parse_notebook(data, "A_2511102441202_Budi.ipynb")

    assert parsed.answers["Q1"] == "Jawaban pertama."
    assert parsed.answers["Q2"] == ""
    assert parsed.answers["Q3"] == "Jawaban ketiga."
    assert parsed.issues == ["Jawaban Q2 kosong."]


def test_ignores_code_cells():
    data = notebook(
        "Nama: Budi\nNIM: 2511102441202\nKelas: A2",
        "TIPE SOAL: A2",
        "(1A) Jawaban: Jawaban asli.",
        code_cells=("(2A) Jawaban: Jawaban dari cell kode",),
    )

    parsed = parse_notebook(data, "A_2511102441202_Budi.ipynb")

    assert parsed.answers["Q1"] == "Jawaban asli."
    assert parsed.answers["Q2"] == ""


def test_rejects_files_that_are_not_notebooks():
    with pytest.raises(NotebookParseError):
        parse_notebook(b"bukan json", "rusak.ipynb")
