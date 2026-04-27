
"""
Prube tecnica Logyca
Camilo Parada
27/04/2026

Pipeline ETL para procesamiento de datos de ventas.

El script implementa un flujo de extracción, transformación y carga (ETL) donde:
- Extrae datos desde un archivo CSV en modo chunk para evitar sobrecarga de memoria.
- Transforma los datos calculando métricas derivadas (total de venta).
- Carga la información en PostgreSQL mediante inserciones por lotes (batch),
  optimizando el rendimiento y reduciendo la carga sobre la base de datos.

Diseñado para soportar grandes volúmenes de datos de manera eficiente y escalable.
"""



import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

import redis 
import time  

conn = psycopg2.connect(
    dbname="sales_db",
    user="jcpgPG",
    password="xoqziq-Qabwy0-bowvis",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

CHUNK_SIZE = 5000


#Funciones ETL
def process_csv(file_path):
    for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):

        # transformación
        chunk["total"] = chunk["quantity"] * chunk["price"]

        insert_batch(chunk)

def insert_batch(df):
    values = [
        (row["date"], row["product_id"], row["quantity"], row["price"], row["total"])
        for _, row in df.iterrows()
    ]

    query = """
        INSERT INTO sales (date, product_id, quantity, price, total)
        VALUES %s
    """

    execute_values(cursor, query, values)
    conn.commit()



    print("Worker ejecutado con exito")


#Conexión Redis
r = redis.Redis(host='localhost', port=6379)

def listen_queue():
        while True:
         print("Escuchando cola...")
         job = r.blpop("csv_queue", timeout=5)

         if job:
            file_path = job[1].decode()
            print(f"Procesando archivo: {file_path}")

            process_csv(file_path)

        else:
         print("Esperando jobs...")

time.sleep(2)


   
            #process_csv(r"G:\Mi unidad\CURSO QA-SELENUM\PRUEBA TECNICA\datta-pipeline\app\worker\ventas_large.csv") # Solo para prueba local

if __name__ == "__main__":
    print("Iniciando worker...")
    listen_queue()
    try:
        listen_queue()
    except KeyboardInterrupt:
         print("\nWorker detenido manualmente")



#cursor.close() #Solo para prubea manual
#conn.close()   #Solo para prubea manual