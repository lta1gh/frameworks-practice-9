"""Библиотека документов (управление коллекцией)."""

from pathlib import Path
from typing import List, Optional

from models import Document
from storage import load_data, save_data
from utils import normalize


class Library:
    """Управляет коллекцией объектов Document."""

    def __init__(self, data_file: Optional[Path] = None) -> None:
        """Инициализирует библиотеку и загружает данные."""
        self.data_file = data_file
        self.documents: List[Document] = []
        self._load()

    def _load(self) -> None:
        """Загружает данные из JSON и создает объекты."""
        raw_data = load_data(self.data_file)
        self.documents = [Document.from_dict(doc) for doc in raw_data]

    def _save(self) -> None:
        """Сохраняет объекты в JSON."""
        raw_data = [doc.to_dict() for doc in self.documents]
        save_data(raw_data, self.data_file)

    def add_document(
        self,
        name: str,
        doc_type: Optional[str] = None,
        volume: Optional[str] = None,
        author: Optional[str] = None,
        location: Optional[str] = None,
    ) -> Document:
        """Создает объект документа и добавляет его в библиотеку."""
        new_doc = Document(name, doc_type, volume, author, location)
        self.documents.append(new_doc)
        self._save()
        return new_doc

    def search_documents(self, query: str) -> List[Document]:
        """Ищет объекты документов по названию."""
        if not query or not query.strip():
            raise ValueError("Поисковый запрос не может быть пустым.")

        query_norm = normalize(query)
        results = [
            doc for doc in self.documents
            if query_norm in normalize(doc.name)
        ]
        return results