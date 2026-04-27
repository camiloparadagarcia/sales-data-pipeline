Prube tecnica Logyca archivo README
Camilo Parada
27/04/2026

Este proyecto implementa un pipeline de procesamiento de datos diseñado para manejar archivos CSV de gran volumen de manera eficiente y escalable.

El sistema permite procesar archivos de ventas de forma asíncrona utilizando una arquitectura desacoplada basada en colas, evitando la sobrecarga de memoria y base de dato

CSV (local)
    ↓
Producer (envía mensaje)
    ↓
Redis (cola)
    ↓
Worker (procesamiento en chunks)
    ↓
PostgreSQL (almacenamiento)




--------------------------------------------------------------------------------

Componentes

1. Producer

Envía el nombre del archivo CSV a la cola Redis.

2. Redis (cola)

Actúa como sistema de mensajería para desacoplar la ingestión del procesamiento.

3. Worker
Escucha la cola
Procesa el archivo en chunks
Inserta datos en PostgreSQL en lotes (batch)
4. PostgreSQL

Base de datos donde se almacenan los datos procesados.

 Tecnologías utilizadas
Python 3.13
PostgreSQL
Redis
Pandas
Psycopg2
Docker (para Redis)

--------------------------------------------------------------------------------
📂 Estructura del proyecto
datta-pipeline/
│
├── app/
│   └── worker/
│       ├── worker.py
│       ├── producer.py
│       ├── test_redis.py
│       └── clear_queue.py
│
├── data/
│   └── ventas_large.csv
│
├── docker-compose.yml
└── README.md

--------------------------------------------------------------------------------

Ejecución del sistema

1. Levantar Redis (Docker)
2. Ejecutar Worker
3. Enviar trabajo (Producer)
4. Verificación  "SELECT COUNT(*) FROM sales;"

*****Opcional: Limpieza de cola con clear_queue.py*****



--------------------------------------------------------------------------------
Automatización con n8n

Se implementa un flujo en n8n para automatizar el cálculo de métricas a partir de los datos procesados.

⚙️ Flujo implementado

El workflow realiza las siguientes acciones:

Ejecuta una consulta periódica sobre la tabla sales
Calcula el total de ventas por día
Inserta los resultados en la tabla sales_daily_summary