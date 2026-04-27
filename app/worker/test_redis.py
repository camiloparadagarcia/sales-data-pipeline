"""
Prube tecnica Logyca
Camilo Parada
27/04/2026

Script de verificación de conexión a Redis.

Este script valida la conectividad con el servicio de Redis ejecutado en entorno local
(contenedor Docker). Realiza una operación básica de escritura (SET) y lectura (GET)
para comprobar que la cola de mensajes está disponible y funcionando correctamente.

Se utiliza como prueba inicial antes de integrar Redis en el flujo principal de
procesamiento asíncrono del sistema.
"""

import redis

r = redis.Redis(host='localhost', port=6379)

r.set("test", "ok")

print(r.get("test"))