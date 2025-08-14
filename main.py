from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware 
import os 
import asyncpg 
from dotenv import load_dotenv 

load_dotenv()  # Carga variables del .env 

app = FastAPI() 

# Configura CORS (permite requests desde tu frontend) 
app.add_middleware( 
    CORSMiddleware, 
    allow_origins=["*"],  # En producción, reemplaza "*" con tu dominio frontend 
    allow_methods=["GET", "POST", "PUT", "DELETE"], 
    allow_headers=["*"], 
) 

# Conexión a Supabase 
async def get_db_connection(): 
    conn = await asyncpg.connect(os.getenv("DATABASE_URL")) 
    return conn 

# Ruta de prueba: Obtener estudiantes 
@app.get("/estudiantes") 
async def get_estudiantes(): 
    conn = await get_db_connection() 
    estudiantes = await conn.fetch("SELECT * FROM estudiantes") 
    await conn.close() 
    return {"data": estudiantes} 

# Ejemplo de otra ruta: Agregar estudiante 
@app.post("/estudiantes") 
async def add_estudiante(nombre: str, id_grado: int): 
    conn = await get_db_connection() 
    await conn.execute( 
        "INSERT INTO estudiantes (nombre, id_grado) VALUES ($1, $2)", 
        nombre, id_grado 
    ) 
    await conn.close() 
    return {"message": "Estudiante agregado"}