-- 1. Список всех документов
SELECT d.id, d.name, d.doc_type, d.author, d.location,
       c.name AS category_name
FROM documents AS d
LEFT JOIN categories AS c ON d.category_id = c.id
ORDER BY d.name;

-- 2. Поиск документов по названию
SELECT id, name, doc_type, author
FROM documents
WHERE name LIKE ? ESCAPE '\'
ORDER BY name;

-- 3. Фильтрация документов по типу
SELECT id, name, doc_type, author
FROM documents
WHERE doc_type = ?
ORDER BY name;

-- 4. Документы по категории
SELECT d.id, d.name, d.doc_type, d.author,
       c.name AS category_name
FROM documents AS d
JOIN categories AS c ON d.category_id = c.id
WHERE c.id = ?
ORDER BY d.name;

-- 5. Полная информация о документе
SELECT d.id, d.name, d.doc_type, d.volume, d.author, d.location,
       c.name AS category_name
FROM documents AS d
LEFT JOIN categories AS c ON d.category_id = c.id
WHERE d.id = ?;

-- 6. Количество документов
SELECT COUNT(*) AS documents_count
FROM documents;

-- 7. Количество документов по типу
SELECT doc_type, COUNT(*) AS documents_count
FROM documents
WHERE doc_type IS NOT NULL
GROUP BY doc_type
ORDER BY documents_count DESC, doc_type;

-- 8. Категории с количеством документов больше заданного порога
SELECT c.name AS category_name, COUNT(d.id) AS documents_count
FROM categories AS c
JOIN documents AS d ON d.category_id = c.id
GROUP BY c.id, c.name
HAVING COUNT(d.id) > ?
ORDER BY documents_count DESC;

-- 9. Документы без автора
SELECT id, name, doc_type, location
FROM documents
WHERE author IS NULL OR author = ''
ORDER BY name;

-- 10. Документы в картотеке
SELECT id, name, doc_type, author, location
FROM documents
WHERE location IS NOT NULL
ORDER BY location, name;

-- 11. Документы с объёмом больше заданного значения
SELECT id, name, volume
FROM documents
WHERE volume IS NOT NULL
  AND CAST(volume AS INTEGER) >= ?
ORDER BY CAST(volume AS INTEGER) DESC;

-- 12. Запросы на конкретный документ
SELECT lr.id, lr.status, lr.message,
       d.name AS document_name,
       u.username
FROM library_requests AS lr
JOIN documents AS d ON d.id = lr.document_id
JOIN users AS u ON u.id = lr.user_id
WHERE lr.document_id = ?;
