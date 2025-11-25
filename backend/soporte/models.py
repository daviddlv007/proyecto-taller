"""
DOMINIO: SOPORTE
Modelos relacionados con notificaciones y mensajes públicos
"""

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import Base

class MensajePublico(Base):
    __tablename__ = "mensajes_publicos"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    correo = Column(String)
    asunto = Column(String)
    mensaje = Column(String)
    fecha = Column(DateTime, default=datetime.utcnow)

class Notificacion(Base):
    __tablename__ = "notificaciones"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    titulo = Column(String)
    mensaje = Column(String)
    tipo = Column(String)
    leido = Column(Integer, default=0)
    fecha = Column(DateTime, default=datetime.utcnow)
    
    # Relación
    usuario = relationship("User", backref="notificaciones")
