-- Top 5 most profitable movies
SELECT title, profit
FROM movies_cleaned
ORDER BY profit DESC
LIMIT 5;

-- Average revenue by genre
SELECT genre, AVG(gross) AS avg_revenue
FROM movies_cleaned
GROUP BY genre;

-- Rating distribution
SELECT rating_category, COUNT(*) AS count
FROM movies_cleaned
GROUP BY rating_category;