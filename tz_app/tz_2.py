"""
 реализовать удаление дубликатов из таблицы без первичного ключа (либо чистым SQl, либо с помощью  фреймворков)
"""


delete_qwery = """
DELETE FROM {table_name}
WHERE rowid NOT IN (
    SELECT MIN(rowid)
    FROM {table_name}
    GROUP BY {unique_cols_str}
    )
"""
