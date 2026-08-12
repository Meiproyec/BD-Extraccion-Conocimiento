import pyodbc
import pandas as pd
import matplotlib.pyplot as plt

# Conexión a SQL Server
conexion = pyodbc.connect(
    r"DRIVER={ODBC Driver 17 for SQL Server};"
    r"SERVER=COMPUMEI\SQLEXPRESS;"
    r"DATABASE=BD_ExtraccionConocimiento;"
    r"Trusted_Connection=yes;"
)

# Consulta: cantidad total vendida por región
consulta = """
SELECT 
    Region,
    SUM(Cantidad) AS TotalVendido
FROM Ventas
GROUP BY Region
ORDER BY TotalVendido DESC;
"""

# Obtener datos de SQL Server
datos = pd.read_sql(consulta, conexion)

# Mostrar los datos
print(datos)

# Crear gráfica
plt.figure(figsize=(8, 5))

plt.bar(datos["Region"], datos["TotalVendido"])

plt.title("Cantidad de productos vendidos por región")
plt.xlabel("Región")
plt.ylabel("Cantidad vendida")

plt.tight_layout()
plt.show()

# Cerrar conexión
conexion.close()