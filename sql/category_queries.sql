SELECT
	COALESCE(pc.Name, 'Saknar kategori') AS ProductCategory,
	COALESCE(SUM(sod.OrderQty), 0) AS UnitCount,
	COALESCE(COUNT(DISTINCT sod.SalesOrderDetailID), 0) AS OrderCount,
	COALESCE(SUM(sod.LineTotal), 0) AS LineTotal
FROM Sales.SalesOrderDetail sod
LEFT JOIN Production.Product p
ON sod.ProductID = p.ProductID
LEFT JOIN Production.ProductSubcategory ps
ON p.ProductSubcategoryID = ps.ProductSubcategoryID
LEFT JOIN Production.ProductCategory pc
ON ps.ProductCategoryID = pc.ProductCategoryID
GROUP BY pc.Name
ORDER BY LineTotal DESC


SELECT SUM(LineTotal)
FROM Sales.SalesOrderDetail
