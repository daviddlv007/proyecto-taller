"""
DOMINIO: SOPORTE - Rutas
Endpoints para notificaciones y mensajes de contacto
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from pydantic import BaseModel
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import get_db, User, Notificacion, MensajePublico
from auth import verify_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

router = APIRouter()
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    user_id = verify_token(credentials.credentials)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

# ==========================================
# NOTIFICACIONES (USUARIO)
# ==========================================

@router.get("/usuario/notificaciones", tags=["usuario", "soporte"])
def get_notificaciones_usuario(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    notificaciones = db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id
    ).order_by(Notificacion.fecha.desc()).all()
    
    return {
        "notificaciones": [
            {
                "id": notif.id,
                "titulo": notif.titulo,
                "mensaje": notif.mensaje,
                "tipo": notif.tipo,
                "leido": bool(notif.leido),
                "fecha": notif.fecha.strftime("%Y-%m-%d %H:%M:%S") if notif.fecha else ""
            }
            for notif in notificaciones
        ]
    }

@router.put("/usuario/notificaciones/{notif_id}/leer", tags=["usuario", "soporte"])
def marcar_notificacion_leida_usuario(notif_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    notificacion = db.query(Notificacion).filter(
        Notificacion.id == notif_id,
        Notificacion.usuario_id == current_user.id
    ).first()
    
    if not notificacion:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    
    notificacion.leido = 1
    db.commit()
    
    return {"message": "Notificación marcada como leída"}

@router.put("/usuario/notificaciones/leer-todas", tags=["usuario", "soporte"])
def marcar_todas_leidas_usuario(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id,
        Notificacion.leido == 0
    ).update({"leido": 1})
    
    db.commit()
    
    return {"message": "Todas las notificaciones marcadas como leídas"}

@router.get("/usuario/notificaciones/no-leidas/count", tags=["usuario", "soporte"])
def count_notificaciones_no_leidas_usuario(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    count = db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id,
        Notificacion.leido == 0
    ).count()
    
    return {"count": count}

# ==========================================
# NOTIFICACIONES (DESARROLLADOR)
# ==========================================

@router.get("/desarrollador/notificaciones", tags=["desarrollador", "soporte"])
def get_notificaciones_desarrollador(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    notificaciones = db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id
    ).order_by(Notificacion.fecha.desc()).all()
    
    return {
        "notificaciones": [
            {
                "id": notif.id,
                "titulo": notif.titulo,
                "mensaje": notif.mensaje,
                "tipo": notif.tipo,
                "leido": bool(notif.leido),
                "fecha": notif.fecha.strftime("%Y-%m-%d %H:%M:%S") if notif.fecha else ""
            }
            for notif in notificaciones
        ]
    }

@router.put("/desarrollador/notificaciones/{notif_id}/leer", tags=["desarrollador", "soporte"])
def marcar_notificacion_leida_desarrollador(notif_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    notificacion = db.query(Notificacion).filter(
        Notificacion.id == notif_id,
        Notificacion.usuario_id == current_user.id
    ).first()
    
    if not notificacion:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    
    notificacion.leido = 1
    db.commit()
    
    return {"message": "Notificación marcada como leída"}

@router.put("/desarrollador/notificaciones/leer-todas", tags=["desarrollador", "soporte"])
def marcar_todas_leidas_desarrollador(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id,
        Notificacion.leido == 0
    ).update({"leido": 1})
    
    db.commit()
    
    return {"message": "Todas las notificaciones marcadas como leídas"}

@router.get("/desarrollador/notificaciones/no-leidas/count", tags=["desarrollador", "soporte"])
def count_notificaciones_no_leidas_desarrollador(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    count = db.query(Notificacion).filter(
        Notificacion.usuario_id == current_user.id,
        Notificacion.leido == 0
    ).count()
    
    return {"count": count}

# ==========================================
# MENSAJES PÚBLICOS
# ==========================================

class MensajeContactoDTO(BaseModel):
    nombre: str
    correo: str
    asunto: str
    mensaje: str

@router.post("/public/contacto", tags=["public", "soporte"])
def enviar_mensaje_contacto(mensaje_data: MensajeContactoDTO, db: Session = Depends(get_db)):
    """Endpoint público para recibir mensajes desde el formulario de contacto"""
    mensaje = MensajePublico(
        nombre=mensaje_data.nombre,
        correo=mensaje_data.correo,
        asunto=mensaje_data.asunto,
        mensaje=mensaje_data.mensaje,
        fecha=datetime.utcnow()
    )
    
    db.add(mensaje)
    db.commit()
    db.refresh(mensaje)
    
    return {
        "message": "Mensaje enviado exitosamente",
        "id": mensaje.id
    }
