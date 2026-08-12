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

# Consulta: ventas por mes
consulta = """
SELECT
    FORMAT(Fecha, 'yyyy-MM') AS Mes,
    SUM(Cantidad * PrecioUnitario) AS Ventas
FROM Ventas
GROUP BY FORMAT(Fecha, 'yyyy-MM')
ORDER BY Mes;
"""

# Obtener datos
datos = pd.read_sql(consulta, conexion)

# Mostrar datos en terminal
print(datos)

# Crear gráfica
plt.figure(figsize=(10, 5))

plt.plot(datos["Mes"], datos["Ventas"], marker="o")

plt.title("Ventas por mes")
plt.xlabel("Mes")
plt.ylabel("Ventas ($)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Cerrar conexión
conexion.close()