-- In 7.sql, write a SQL query to count the number of players who bat (or batted) right-handed and throw (or threw) left-handed, or vice versa.
SELECT COUNT("throws")
FROM "players"
WHERE "birth_state"='PA'
ORDER BY "debut" DESC, "first_name" ASC, "last_name" ASC;
