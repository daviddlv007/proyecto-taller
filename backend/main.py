from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime
import rutas_desarrollador
import rutas_usuario
import ml_endpoints
import admin_routes
import stripe_routes
import ai_search_routes
from database import get_db, MensajePublico
from pydantic import BaseModel

# Importar rutas de dominios
from usuarios import routes as usuarios_routes
from soporte import routes as soporte_routes

app = FastAPI(
    title="AppSwap API",
    description="API para la plataforma de compra/venta de aplicaciones web",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173", 
        "http://127.0.0.1:5173",
        "http://localhost:5174", 
        "http://localhost:5175", 
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://software2dlv.duckdns.org",
        "https://api.software2dlv.duckdns.org"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas de dominios (nuevo)
app.include_router(usuarios_routes.router)
app.include_router(soporte_routes.router)

# Incluir rutas antiguas (mantener compatibilidad)
app.include_router(rutas_desarrollador.router)
app.include_router(rutas_usuario.router)
app.include_router(ml_endpoints.router)
app.include_router(admin_routes.router)
app.include_router(stripe_routes.router)
app.include_router(ai_search_routes.router)

@app.get("/")
def read_root():
    return {"message": "AppSwap API - Backend funcionando correctamente"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "appswap-backend"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)