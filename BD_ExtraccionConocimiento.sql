CREATE DATABASE BD_ExtraccionConocimiento;
GO
USE BD_ExtraccionConocimiento;
GO

CREATE TABLE Ventas(
    IdVenta INT IDENTITY(1,1) PRIMARY KEY,
    Fecha DATE NOT NULL,
    Region VARCHAR(30) NOT NULL,
    Producto VARCHAR(50) NOT NULL,
    Cantidad INT NOT NULL,
    PrecioUnitario DECIMAL(10,2) NOT NULL
);
GO

INSERT INTO Ventas(Fecha,Region,Producto,Cantidad,PrecioUnitario) VALUES
('2026-01-05','Norte','Laptop',2,18500),
('2026-01-08','Centro','Monitor',5,4200),
('2026-01-12','Sur','Teclado',8,850),
('2026-01-18','Norte','Mouse',12,450),
('2026-02-03','Centro','Laptop',3,18500),
('2026-02-10','Sur','Monitor',4,4200),
('2026-02-14','Norte','Teclado',10,850),
('2026-02-20','Centro','Mouse',15,450),
('2026-03-02','Sur','Laptop',4,18500),
('2026-03-09','Norte','Monitor',6,4200),
('2026-03-15','Centro','Teclado',12,850),
('2026-03-22','Sur','Mouse',18,450),
('2026-04-04','Centro','Laptop',5,18500),
('2026-04-11','Norte','Monitor',7,4200),
('2026-04-16','Sur','Teclado',14,850),
('2026-04-24','Centro','Mouse',20,450),
('2026-05-03','Norte','Laptop',6,18500),
('2026-05-09','Sur','Monitor',8,4200),
('2026-05-15','Centro','Teclado',16,850),
('2026-05-25','Norte','Mouse',22,450),
('2026-06-02','Sur','Laptop',5,18500),
('2026-06-10','Centro','Monitor',9,4200),
('2026-06-18','Norte','Teclado',18,850),
('2026-06-26','Sur','Mouse',25,450);
GO

-- 1) Consulta de todo 
SELECT *, Cantidad * PrecioUnitario AS Importe
FROM Ventas
ORDER BY Fecha;
GO


SELECT
    SUM(Cantidad * PrecioUnitario) AS VentasTotales,
    SUM(Cantidad) AS UnidadesVendidas,
    COUNT(*) AS NumeroRegistros,
    AVG(Cantidad * PrecioUnitario) AS PromedioPorRegistro
FROM Ventas;
GO

-- 3) Ventas por mes
SELECT
    FORMAT(Fecha,'yyyy-MM') AS Mes,
    SUM(Cantidad * PrecioUnitario) AS Ventas
FROM Ventas
GROUP BY FORMAT(Fecha,'yyyy-MM')
ORDER BY Mes;
GO

-- 4) Ventas por producto
SELECT
    Producto,
    SUM(Cantidad) AS Unidades,
    SUM(Cantidad * PrecioUnitario) AS Ventas
FROM Ventas
GROUP BY Producto
ORDER BY Ventas DESC;
GO

-- 5) Ventas por región
SELECT
    Region,
    SUM(Cantidad * PrecioUnitario) AS Ventas
FROM Ventas
GROUP BY Region
ORDER BY Ventas DESC;
GO

-- 6) producto con mayor venta
SELECT TOP 1
    Producto,
    SUM(Cantidad * PrecioUnitario) AS Ventas
FROM Ventas
GROUP BY Producto
ORDER BY Ventas DESC;
GO