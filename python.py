from fastapi import FastAPI
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Database connection details
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "blogdb")
DB_USER = os.getenv("DB_USER", "shivam")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

@app.get("/")
def home():
    return {"message": "Hello World! FastAPI is connected to PostgreSQL."}

@app.get("/db-check")
def db_check():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        cur.close()
        conn.close()
        return {"status": "success", "database_version": db_version[0]}
    except Exception as e:
        return {"status": "error", "message": str(e)}
