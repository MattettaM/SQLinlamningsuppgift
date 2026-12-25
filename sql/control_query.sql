SELECT SUM(LineTotal) LineTotalSum
FROM Sales.SalesOrderDetail sod


SELECT
	st.Name RegionName,
	COUNT(DISTINCT c.CustomerID) CustomerCount,
	COUNT(DISTINCT soh.SalesOrderID) OrderCount
FROM Sales.SalesTerritory st
INNER JOIN Sales.Customer c
ON st.TerritoryID = c.TerritoryID
LEFT JOIN Sales.SalesOrderHeader soh
ON c.CustomerID = soh.CustomerID
WHERE st.Name = 'Southwest'
GROUP BY st.Name

