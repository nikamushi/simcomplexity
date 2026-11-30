"""Notebook extraction.

Mirrors the research pipeline in ``notebooks/00_ekstraksi_dan_pemeriksaan_dataset``
so the app reads the same NIM, type, and answers as the notebooks. Notebooks are
only read as data; no cell is ever executed.
"""

from __future__ import annotations

import html
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import nbformat
from bs4 import BeautifulSoup

MARKERS = {
    "Q1": r"\(1A\)\s*Jawaban\s*:",
    "Q2": r"\(2A\)\s*Jawaban\s*:",
    "Q3": r"\(3A\)\s*Jawaban\s*:",
}
QUESTION_KEYS = ("Q1", "Q2", "Q3")


class NotebookParseError(Exception):
    """Raised when an upload is not a readable notebook."""


@dataclass
class ParsedNotebook:
    filename: str
    nim: str | None
    tipe: str | None
    answers: dict[str, str] = field(
        default_factory=lambda: {"Q1": "", "Q2": "", "Q3": ""}
    )
    issues: list[str] = field(default_factory=list)


def clean_text(text: str) -> str:
    """Strip HTML and Markdown formatting, keeping the visible text."""
    if not text:
        return ""

    text = html.unescape(text)
    text = BeautifulSoup(text, "html.parser").get_text(" ")
    text = re.sub(r"!\[.*?\]\(.*?\)", " ", text)
    text = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", text)
    text = re.sub(r"[`*_~]", "", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def _markdown_sources(cells) -> list[str]:
    return [
        "".join(cell.get("source", []))
        for cell in cells
        if cell.get("cell_type") == "markdown"
    ]


def _read_cells(notebook) -> list:
    if isinstance(notebook, dict):
        return notebook.get("cells", [])
    return notebook.cells


def extract_identity(cells) -> dict[str, str | None]:
    identity_text = ""
    for source in _markdown_sources(cells):
        if re.search(r"\bNIM\b", source, re.IGNORECASE):
            identity_text += " " + clean_text(source)

    name_match = re.search(
        r"NAMA\s*[:=]\s*(.*?)(?=\s+NIM\s*[:=]|$)", identity_text, re.IGNORECASE
    )
    nim_match = re.search(r"NIM\s*[:=]\s*([0-9]+)", identity_text, re.IGNORECASE)
    class_match = re.search(r"KELAS\s*[:=]\s*(.*?)(?=$)", identity_text, re.IGNORECASE)

    return {
        "nama": name_match.group(1).strip() if name_match else None,
        "nim": nim_match.group(1).strip() if nim_match else None,
        "kelas": class_match.group(1).strip() if class_match else None,
    }


def extract_type(cells, filename: str) -> str | None:
    for source in _markdown_sources(cells):
        match = re.search(r"TIPE SOAL\s*:\s*(A1|A2)", source, re.IGNORECASE)
        if match:
            return match.group(1).upper()

    match = re.search(r"A[12]", Path(filename).name.upper())
    return match.group(0) if match else None


def extract_answers(cells) -> dict[str, str]:
    answers = {"Q1": "", "Q2": "", "Q3": ""}

    for source in _markdown_sources(cells):
        cleaned = clean_text(source)
        for question, pattern in MARKERS.items():
            match = re.search(pattern, cleaned, re.IGNORECASE)
            if match and not answers[question]:
                rest = cleaned[match.end() :]
                following = [
                    next_match.start()
                    for other in MARKERS.values()
                    if (next_match := re.search(other, rest, re.IGNORECASE))
                ]
                if following:
                    rest = rest[: min(following)]
                answers[question] = rest.strip()

    return answers


def nim_from_filename(filename: str) -> str | None:
    match = re.search(r"(\d{8,})", Path(filename).name)
    return match.group(1) if match else None


def parse_notebook(data: bytes, filename: str) -> ParsedNotebook:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise NotebookParseError("File bukan teks UTF-8 yang valid.") from error

    try:
        notebook = nbformat.reads(text, as_version=4)
    except (nbformat.validator.ValidationError, json.JSONDecodeError, ValueError) as error:
        raise NotebookParseError("Struktur notebook tidak valid.") from error

    cells = _read_cells(notebook)
    identity = extract_identity(cells)

    nim = identity["nim"] or nim_from_filename(filename)
    tipe = extract_type(cells, filename)
    answers = extract_answers(cells)

    parsed = ParsedNotebook(filename=filename, nim=nim, tipe=tipe, answers=answers)

    if nim is None:
        parsed.issues.append("NIM tidak ditemukan pada isi notebook maupun nama file.")
    if tipe is None:
        parsed.issues.append("Tipe soal A1/A2 tidak ditemukan.")

    for question in QUESTION_KEYS:
        if not answers[question]:
            parsed.issues.append(f"Jawaban {question} kosong.")

    return parsed
