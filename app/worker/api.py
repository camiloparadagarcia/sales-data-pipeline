from fastapi import FastAPI, UploadFile, File
import psycopg2
import redis
import uuid
import os

app = FastAPI()

# conexión Redis
r = redis.Redis(host='localhost', port=6379)

UPLOAD_FOLDER = "data"

# asegúrate que exista la carpeta
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def get_connection():
 return psycopg2.connect(
    dbname="sales_db",
    user="jcpgPG",
    password="xoqziq-Qabwy0-bowvis",
    host="127.0.0.1",
    port="5432",
    client_encoding="UTF8"
)


@app.get("/sales/summary")
def get_sales_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, total_sales
        FROM sales_daily_summary
        ORDER BY date;
    """)

    rows = cursor.fetchall()

    result = [
        {"date": str(r[0]), "total_sales": float(r[1])}
        for r in rows
    ]

    cursor.close()
    conn.close()

    return result


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # generar job_id
    job_id = str(uuid.uuid4())

    # ruta archivo
    file_path = os.path.join(UPLOAD_FOLDER, f"{job_id}_{file.filename}")

    # guardar archivo (simula blob storage)
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # enviar a cola (simula Azure Queue)
    r.lpush("csv_queue", file_path)

    # respuesta inmediata
    return {
        "job_id": job_id,
        "status": "queued"
    }