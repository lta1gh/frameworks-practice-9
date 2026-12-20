"""CLI-приложение DocLib"""

from typing import Optional

from library import Library
from models import Document


def print_document(index: int, document: Document) -> None:
    """Печатает один документ."""
    print(f"{index}. Название: {document.name}")
    if document.doc_type:
        print(f"   Тип: {document.doc_type}")
    if document.volume:
        print(f"   Объем: {document.volume}")
    if document.author:
        print(f"   Автор: {document.author}")
    if document.location:
        print(f"   Место хранения: {document.location}")
    print()


def run() -> None:
    """Запускает интерактивный режим."""
    library = Library()

    print("Добро пожаловать в систему управления документами.")
    print(f"Загружено документов: {len(library.documents)}")

    while True:
        print("\nВыберите действие:")
        print("1. Добавить документ")
        print("2. Поиск документов по названию")
        print("3. Выйти")

        try:
            choice = input("Введите номер действия: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nВыключение...")
            break

        if choice == "1":
            try:
                name = input(
                    "Введите название документа (обязательно): "
                ).strip()
                doc_type = input(
                    "Введите тип документа (Enter для пропуска): "
                ).strip()
                volume = input(
                    "Введите объем документа (Enter для пропуска): "
                ).strip()
                author = input(
                    "Введите автора документа (Enter для пропуска): "
                ).strip()
                location = input(
                    "Введите место хранения (Enter для пропуска): "
                ).strip()

                library.add_document(
                    name,
                    doc_type or None,
                    volume or None,
                    author or None,
                    location or None,
                )
            except (EOFError, KeyboardInterrupt):
                print("\nВыключение...")
                break
            except (ValueError, RuntimeError) as exc:
                print(f"Ошибка: {exc}")
            else:
                print(f"Документ '{name.strip()}' успешно добавлен.")

        elif choice == "2":
            try:
                query = input(
                    "Введите название или часть названия: "
                ).strip()
                results = library.search_documents(query)
            except (EOFError, KeyboardInterrupt):
                print("\nВыключение...")
                break
            except (ValueError, RuntimeError) as exc:
                print(f"Ошибка: {exc}")
            else:
                if results:
                    print(f"\nНайдено документов: {len(results)}")
                    for index, document in enumerate(results, 1):
                        print_document(index, document)
                else:
                    print("Документы не найдены.")

        elif choice == "3":
            print("Выключение...")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


if __name__ == "__main__":
    run()