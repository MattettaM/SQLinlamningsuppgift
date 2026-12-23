SELECT
	SUM(sod.LineTotal) AS LineTotal,
	FORMAT(soh.OrderDate, 'yyyy-MM') AS OrderDate
FROM Sales.SalesOrderDetail sod
LEFT JOIN Sales.SalesOrderHeader soh
ON sod.SalesOrderID = soh.SalesOrderID
WHERE LineTotal > 0
GROUP BY FORMAT(soh.OrderDate, 'yyyy-MM')
ORDER BY FORMAT(soh.OrderDate, 'yyyy-MM')

SELECT
	SUM(sod.LineTotal),
	FORMAT(soh.OrderDate, 'yyyy-MM-dd') AS OrderDate
FROM Sales.SalesOrderDetail sod
LEFT JOIN Sales.SalesOrderHeader soh
ON sod.SalesOrderID = soh.SalesOrderID
GROUP BY FORMAT(soh.OrderDate, 'yyyy-MM-dd')
ORDER BY FORMAT(soh.OrderDate, 'yyyy-MM-dd')