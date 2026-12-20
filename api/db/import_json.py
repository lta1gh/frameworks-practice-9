import json
from pathlib import Path

from db.database import get_connection


BASE_DIR = Path(__file__).resolve().parent.parent
ROOMS_FILE = BASE_DIR / "documents.json"


def load_json(filename):
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def import_documents(conn):
    documents = load_json(ROOMS_FILE)

    category_ids = {}
    category_names = sorted(
        {
            str(document.get("type") or "Без категории").strip()
            or "Без категории"
            for document in documents
        }
    )
    for name in category_names:
        conn.execute(
            "INSERT INTO categories (name) VALUES (?) "
            "ON CONFLICT(name) DO UPDATE SET name = excluded.name",
            (name,),
        )
        category_id = conn.execute(
            "SELECT id FROM categories WHERE name = ?",
            (name,),
        ).fetchone()["id"]
        category_ids[name] = category_id

    conn.execute("DELETE FROM documents")
    conn.executemany(
        """
        INSERT INTO documents (
            id, name, doc_type, volume, author, location, category_id
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                index,
                document.get("name"),
                document.get("type"),
                document.get("volume"),
                document.get("author"),
                document.get("location"),
                category_ids[
                    str(document.get("type") or "Без категории").strip()
                    or "Без категории"
                ],
            )
            for index, document in enumerate(documents, start=1)
        ],
    )


def main():
    conn = get_connection()
    try:
        conn.executescript(
            (BASE_DIR / "sql" / "schema.sql").read_text(encoding="utf-8")
        )
        import_documents(conn)
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    main()
