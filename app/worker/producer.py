"""
Prube tecnica Logyca
Camilo Parada
27/04/2026

Script productor de mensajes para la cola Redis.

Este script envía a la cola el nombre del archivo CSV que debe ser procesado.
Simula el comportamiento de un sistema de ingestión que delega el procesamiento
a un worker asíncrono.
"""

import redis

r = redis.Redis(host='localhost', port=6379)

# enviar archivo a la cola
r.lpush("csv_queue", r"G:\Mi unidad\CURSO QA-SELENUM\PRUEBA TECNICA\datta-pipeline\data\ventas_large.csv")

print("Job enviado a la cola ")