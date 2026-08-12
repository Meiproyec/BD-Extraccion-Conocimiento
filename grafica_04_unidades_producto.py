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

# Consulta: unidades vendidas por producto
consulta = """
SELECT
    Producto,
    SUM(Cantidad) AS Unidades
FROM Ventas
GROUP BY Producto
ORDER BY Unidades DESC;
"""

# Obtener datos
datos = pd.read_sql(consulta, conexion)

# Mostrar datos
print(datos)

# Crear gráfica
plt.figure(figsize=(10, 6))

plt.bar(datos["Producto"], datos["Unidades"])

plt.title("Unidades vendidas por producto")
plt.xlabel("Producto")
plt.ylabel("Unidades vendidas")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Cerrar conexión
conexion.close()