
"""

Prube tecnica Logyca-generador de CSV
Camilo Parada
27/04/2026


Generador de datos sintéticos para pruebas de procesamiento ETL.

Este script crea un archivo CSV con registros de ventas simulados, incluyendo
fecha, identificador de producto, cantidad y precio. Los datos se generan de forma
aleatoria dentro de rangos definidos para representar escenarios realistas.

El objetivo es permitir la validación del sistema frente a grandes volúmenes de datos,
facilitando pruebas de rendimiento, procesamiento por chunks y carga en base de datos.
"""


import pandas as pd
import random
from datetime import datetime, timedelta

rows = 50000  #  Cambiar el numero, para aumentar la cantidad de datos generados

data = []

start_date = datetime(2026, 1, 1)

for i in range(rows):
    date = start_date + timedelta(days=random.randint(0, 30))
    product_id = random.randint(100, 200)
    quantity = random.randint(1, 10)
    price = random.randint(1000, 10000)

    data.append([date.strftime("%Y-%m-%d"), product_id, quantity, price])

df = pd.DataFrame(data, columns=["date", "product_id", "quantity", "price"])

df.to_csv("ventas_large.csv", index=False)

print("CSV generado con éxito")