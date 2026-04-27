Prueba técnica Logyca – Data Pipeline

Autor: Camilo Parada
Fecha: 27/04/2026

Este proyecto implementa un pipeline de procesamiento de datos orientado a manejar archivos CSV de gran volumen de manera eficiente, escalable y desacoplada.

La solución está diseñada para procesar información de ventas de forma asíncrona, evitando sobrecarga de memoria mediante procesamiento en chunks y utilizando un sistema de colas para separar la ingestión del procesamiento.


*****************************************************************************************************
 Arquitectura del sistema

El flujo completo del sistema es el siguiente:

POST /upload (API)
        ↓
Almacenamiento local (simula Azure Blob Storage)
        ↓
Redis (cola - simula Azure Queue)
        ↓
Worker (procesamiento en chunks)
        ↓
PostgreSQL (tabla sales)
        ↓
n8n (automatización periódica)
        ↓
Tabla sales_daily_summary
        ↓
GET /sales/summary (API)

Este diseño permite desacoplar cada componente y facilita la escalabilidad del sistema.


*****************************************************************************************************

 Componentes

 *****************************************************************************************************
API (FastAPI)

El sistema expone dos endpoints principales:

POST /upload
Recibe un archivo CSV, lo almacena localmente y envía un mensaje a la cola para su procesamiento.
Responde inmediatamente con un identificador (job_id).
GET /sales/summary
Permite consultar las métricas agregadas de ventas por día.
Redis (cola)

Se utiliza como sistema de mensajería para desacoplar la recepción de archivos del procesamiento.
Actúa como una simulación de Azure Queue.

*****************************************************************************************************

Worker
Escucha continuamente la cola Redis
Procesa archivos CSV en bloques (chunks) para optimizar memoria
Inserta los datos en PostgreSQL en formato batch
PostgreSQL

Base de datos principal donde se almacenan los datos procesados en la tabla sales.

*****************************************************************************************************

n8n

Se implementa un workflow que:

Consulta periódicamente la tabla sales
Calcula el total de ventas por día
Inserta los resultados en la tabla sales_daily_summary

Esto automatiza la generación de métricas sin intervención manual.

 Simulación de servicios cloud

Para efectos de la prueba, se simulan servicios de Azure:

Azure Blob Storage → almacenamiento local (data/)
Azure Queue → Redis

Esto permite mantener la arquitectura sin depender de servicios externos.

 Ejecución del sistema
Levantar Redis con Docker
docker-compose up -d
Ejecutar el worker
python worker.py
Ejecutar el API
uvicorn api:app --reload
Levantar n8n (si no está activo)
docker start n8n
 Endpoints
POST /upload

Permite cargar un archivo CSV con estructura:

date,product_id,quantity,price

Ejemplo de respuesta:

{
  "job_id": "uuid",
  "status": "queued"
}
GET /sales/summary

Retorna el total de ventas agregadas por día.

*****************************************************************************************************

 Tecnologías utilizadas


Python 3.13
FastAPI
Redis
PostgreSQL
Pandas
Psycopg2
n8n
Docker


*****************************************************************************************************

 Estructura del proyecto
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
├── requirements.txt
├── README.md

*****************************************************************************************************

 Notas finales

El sistema está diseñado para ser modular y escalable.
En un entorno productivo, los componentes locales pueden ser reemplazados directamente por servicios cloud equivalentes sin modificar la arquitectura general.


*****************************************************************************************************