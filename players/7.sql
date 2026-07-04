-- In 7.sql, write a SQL query to count the number of players who bat (or batted) right-handed and throw (or threw) left-handed, or vice versa.
SELECT COUNT(*)
FROM "players"
WHERE "throws"='L' AND "bats"='R' OR "throws"='R' AND "bats"='L';

