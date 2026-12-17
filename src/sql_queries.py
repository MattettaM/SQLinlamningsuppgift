'''Queries for getting data from the SQL database'''

CATEGORY_LINETOTAL = '''
SELECT
	sod.SalesOrderID,
	sod.OrderQty,
	p.Name AS ProductName,
	ps.Name AS SubcategoryName,
	pc.Name AS CategoryName,
	sod.LineTotal
FROM Sales.SalesOrderDetail sod
LEFT JOIN Production.Product p
ON sod.ProductID = p.ProductID
LEFT JOIN Production.ProductSubcategory ps
ON p.ProductSubcategoryID = ps.ProductSubcategoryID
LEFT JOIN Production.ProductCategory pc
ON ps.ProductCategoryID = pc.ProductCategoryID
'''
