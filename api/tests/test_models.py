"""Тесты класса Document."""

import pytest

from models import Document


def test_document_init_and_attributes() -> None:
    """Проверяет инициализацию и атрибуты объекта."""
    doc = Document(
        name="Отчёт",
        doc_type="Документ",
        volume="10",
        author="Иванов",
    )
    assert doc.name == "Отчёт"
    assert doc.doc_type == "Документ"
    assert doc.volume == "10"
    assert doc.author == "Иванов"
    assert doc.location is None


def test_document_str() -> None:
    """Проверяет строковое представление."""
    doc = Document("Отчёт", volume="10")
    assert str(doc) == "Название: Отчёт, Объем: 10"


def test_document_to_from_dict() -> None:
    """Проверяет сериализацию и десериализацию."""
    doc = Document("Демо", location="Полка 1")
    data = doc.to_dict()

    assert data["name"] == "Демо"
    assert data["location"] == "Полка 1"

    restored_doc = Document.from_dict(data)
    assert isinstance(restored_doc, Document)
    assert restored_doc.name == "Демо"
    assert restored_doc.location == "Полка 1"


def test_document_requires_name() -> None:
    """Проверяет, что пустое имя вызывает ошибку."""
    with pytest.raises(ValueError):
        Document("   ")