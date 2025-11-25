"""
DOMINIO: USUARIOS
Modelos relacionados con usuarios, roles y autenticación
"""

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import Base

class Rol(Base):
    __tablename__ = "roles"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    
    usuarios = relationship("User", back_populates="rol_obj")

class User(Base):
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    correo = Column(String, unique=True, index=True)
    nombre = Column(String)
    contrasena = Column(String)
    rol_id = Column(Integer, ForeignKey("roles.id"))
    
    rol_obj = relationship("Rol", back_populates="usuarios")
    aplicaciones_desarrollador = relationship("App", back_populates="propietario", foreign_keys="App.propietario_id")
    compras = relationship("Payment", back_populates="comprador", foreign_keys="Payment.comprador_id")
    resenas = relationship("Review", back_populates="autor")

class LogSesion(Base):
    __tablename__ = "logs_sesiones"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    fecha = Column(DateTime, default=datetime.utcnow)
    accion = Column(String)  # "login" o "logout"
    
    # Relación
    usuario = relationship("User", backref="logs_sesiones")
