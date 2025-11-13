from fastapi import FastAPI
import psycopg2
import redis

app = FastAPI()

pgsql = psycopg2.connect(
    host="postgresql-master",
    database="elearning",
    user="elearning",
    password="password"
)
r = redis.Redis(host="redis", port=6379, password="password")

@app.get("/health")
def health_check():
    return {"status": "healthy"}