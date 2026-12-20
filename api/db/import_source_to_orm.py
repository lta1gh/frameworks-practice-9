import os
import sqlite3
import sys
from pathlib import Path

import django
from django.contrib.auth import get_user_model
from django.db import transaction


BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.library.models import Category, Document
from apps.requests_app.models import LibraryRequest


SOURCE_DB = BASE_DIR / "data" / "doclib.sqlite"


def main():
    if not SOURCE_DB.exists():
        raise FileNotFoundError(f"Исходная база не найдена: {SOURCE_DB}")

    with sqlite3.connect(SOURCE_DB) as connection:
        connection.row_factory = sqlite3.Row
        categories = connection.execute(
            "SELECT id, name FROM categories ORDER BY id"
        ).fetchall()
        documents = connection.execute(
            """
            SELECT id, name, doc_type, volume, author, location, category_id
            FROM documents
            ORDER BY id
            """
        ).fetchall()
        users = connection.execute(
            "SELECT id, username, full_name FROM users ORDER BY id"
        ).fetchall()
        requests = connection.execute(
            """
            SELECT id, user_id, document_id, message, status
            FROM library_requests
            ORDER BY id
            """
        ).fetchall()

    user_model = get_user_model()
    with transaction.atomic():
        category_map = {}
        for row in categories:
            category, _ = Category.objects.update_or_create(
                pk=row["id"],
                defaults={"name": row["name"]},
            )
            category_map[row["id"]] = category

        document_map = {}
        for row in documents:
            document, _ = Document.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "name": row["name"],
                    "doc_type": row["doc_type"] or "",
                    "volume": row["volume"] or "",
                    "author": row["author"] or "",
                    "location": row["location"] or "",
                    "category": category_map.get(row["category_id"]),
                },
            )
            document_map[row["id"]] = document

        user_map = {}
        for row in users:
            user = user_model.objects.filter(username=row["username"]).first()
            if user is None:
                user = user_model(username=row["username"])
                user.set_unusable_password()
            user.first_name = row["full_name"] or ""
            user.save()
            user_map[row["id"]] = user

        for row in requests:
            user = user_map.get(row["user_id"])
            document = document_map.get(row["document_id"])
            if user is None or document is None:
                continue
            LibraryRequest.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "user": user,
                    "document": document,
                    "message": row["message"] or "",
                    "status": row["status"] or LibraryRequest.Status.PENDING,
                },
            )

    print("Перенос данных завершён.")
    print(f"Категорий: {Category.objects.count()}")
    print(f"Документов: {Document.objects.count()}")
    print(f"Пользователей источника: {len(users)}")
    print(f"Запросов: {LibraryRequest.objects.count()}")


if __name__ == "__main__":
    main()
