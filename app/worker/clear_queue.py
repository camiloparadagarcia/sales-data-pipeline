"""
Prube tecnica Logyca-Borrado queue
Camilo Parada
27/04/2026

Script de limpieza de la cola Redis (uso opcional).

Este script permite eliminar manualmente todos los mensajes pendientes en la cola
de procesamiento (csv_queue). Su uso está destinado únicamente a entornos de
desarrollo y pruebas, donde es necesario reiniciar el estado del sistema.

Motivación:
Durante las pruebas, pueden quedar mensajes inválidos o antiguos en la cola
(rutas incorrectas, archivos inexistentes, etc.), lo que puede provocar errores
en el worker. Este script permite limpiar la cola de forma controlada.

Importante:
- NO debe ejecutarse en entornos productivos sin validación previa.
- Elimina TODOS los mensajes pendientes en la cola.
- Se recomienda su uso antes de pruebas controladas.

Uso:
    python clear_queue.py
"""
import redis

r = redis.Redis(host='localhost', port=6379)
r.delete("csv_queue")

print("Cola limpia")