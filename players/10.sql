-- In 10.sql, write SQL query to answer a question of your choice. This query should:
-- Make use of AS to rename a column
-- Involve at least condition, using WHERE
-- Sort by at least one column using ORDER BY
SELECT "first_name" AS "first name NY" , "last_name" AS "last name NY"
FROM "players"
WHERE "birth_state"='NY'
ORDER BY "first_name" ASC, "last_name" ASC;
