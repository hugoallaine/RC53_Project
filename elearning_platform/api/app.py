from fastapi import FastAPI
import psycopg2
import redis
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
    
pgsql = psycopg2.connect(
    host=os.getenv("POSTGRESQL_REPLICATION_MASTER_HOST", "elearning_database_master"),
    database=os.getenv("POSTGRESQL_DB", "elearning_default_db"),
    user=os.getenv("POSTGRESQL_USER", "elearning_default_user"),
    password=os.getenv("POSTGRESQL_PASSWORD", "elearning_default_password"),
)
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis_default_host"), port=6379, password=os.getenv("REDIS_PASSWORD", "elearning_default_password"))

@app.get("/health")
def health_check():
    return {"status": "healthy"}