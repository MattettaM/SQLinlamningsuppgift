SELECT
	SUM(sod.LineTotal) LineTotal,
	st.Name
FROM Sales.SalesOrderDetail sod
LEFT JOIN Sales.SalesOrderHeader soh
ON sod.SalesOrderID = soh.SalesOrderID
LEFT JOIN Sales.SalesTerritory st
ON soh.TerritoryID = st.TerritoryID
GROUP BY st.Name
ORDER BY SUM(sod.LineTotal) DESC