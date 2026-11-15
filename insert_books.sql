-- SQLite
DELETE FROM bookmodule_book
WHERE id NOT IN (
    SELECT MIN(id)
    FROM bookmodule_book
    GROUP BY title, author, price, edition
);

SELECT * FROM bookmodule_book;