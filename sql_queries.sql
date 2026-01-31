

SELECT SUM(revenue) AS total_revenue FROM supermarket_sales ;  -- taking total revenue

-- revenue by city in each branch
SELECT Branch, City , SUM(revenue) AS revenue FROM supermarket_sales GROUP BY Branch , City ;

-- top 7 products by quntity sold in supermarket

SELECT product line , SUM(Quantity) AS total_sold FROM supermarket_sales GROUP BY product line ORDER BY total_sold DESC LIMIT 7 ;
