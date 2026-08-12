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

# Consulta: ventas por producto
consulta = """
SELECT
    Producto,
    SUM(Cantidad) AS Unidades,
    SUM(Cantidad * PrecioUnitario) AS Ventas
FROM Ventas
GROUP BY Producto
ORDER BY Ventas DESC;
"""

# Obtener datos
datos = pd.read_sql(consulta, conexion)

# Mostrar datos
print(datos)

# Crear gráfica
plt.figure(figsize=(10, 6))

plt.bar(datos["Producto"], datos["Ventas"])

plt.title("Ventas por producto")
plt.xlabel("Producto")
plt.ylabel("Ventas ($)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Cerrar conexión
conexion.close()