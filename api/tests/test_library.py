"""Тесты класса Library."""

from pathlib import Path

import pytest

from library import Library
from models import Document


def test_library_add_and_load(tmp_path: Path) -> None:
    """Проверяет добавление и загрузку объектов из JSON."""
    data_file = tmp_path / "documents.json"
    
    lib = Library(data_file)
    lib.add_document("Отчёт", volume="31")

    new_lib = Library(data_file)
    assert len(new_lib.documents) == 1
    assert isinstance(new_lib.documents[0], Document)
    assert new_lib.documents[0].name == "Отчёт"


def test_library_search(tmp_path: Path) -> None:
    """Проверяет поиск объектов в коллекции."""
    lib = Library(tmp_path / "documents.json")
    
    lib.add_document("Отчёт за квартал")
    lib.add_document("Демо-1")

    results = lib.search_documents("ОТЧЕТ")
    
    assert len(results) == 1
    assert isinstance(results[0], Document)
    assert results[0].name == "Отчёт за квартал"


def test_library_search_empty_query(tmp_path: Path) -> None:
    """Проверяет ошибку при пустом запросе."""
    lib = Library(tmp_path / "documents.json")
    
    with pytest.raises(ValueError):
        lib.search_documents("  ")