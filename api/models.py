"""Модели предметной области."""

from typing import Any, Dict, Optional

from utils import clean_optional, validate_name


class Document:
    """Класс, представляющий документ."""

    def __init__(
        self,
        name: str,
        doc_type: Optional[str] = None,
        volume: Optional[str] = None,
        author: Optional[str] = None,
        location: Optional[str] = None,
    ) -> None:
        """Инициализирует объект документа."""
        self.name: str = validate_name(name)
        self.doc_type: Optional[str] = clean_optional(doc_type)
        self.volume: Optional[str] = clean_optional(volume)
        self.author: Optional[str] = clean_optional(author)
        self.location: Optional[str] = clean_optional(location)

    def __str__(self) -> str:
        """Строковое представление документа."""
        parts = [f"Название: {self.name}"]
        if self.doc_type:
            parts.append(f"Тип: {self.doc_type}")
        if self.volume:
            parts.append(f"Объем: {self.volume}")
        if self.author:
            parts.append(f"Автор: {self.author}")
        if self.location:
            parts.append(f"Место хранения: {self.location}")
        return ", ".join(parts)

    def to_dict(self) -> Dict[str, Any]:
        """Преобразует объект в словарь для JSON."""
        return {
            "name": self.name,
            "type": self.doc_type,
            "volume": self.volume,
            "author": self.author,
            "location": self.location,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Document":
        """Создает объект из словаря (данных JSON)."""
        return cls(
            name=data.get("name", ""),
            doc_type=data.get("type"),
            volume=data.get("volume"),
            author=data.get("author"),
            location=data.get("location"),
        )