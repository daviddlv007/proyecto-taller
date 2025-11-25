"""
DOMINIO: APLICACIONES
Modelos relacionados con apps, categorías, reseñas y favoritos
"""

from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import Base

class Categoria(Base):
    __tablename__ = "categorias"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    
    aplicaciones = relationship("App", back_populates="categoria_obj")

class App(Base):
    __tablename__ = "aplicaciones"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    descripcion = Column(String)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    url_aplicacion = Column(String)
    propietario_id = Column(Integer, ForeignKey("usuarios.id"))
    imagen_portada = Column(String, nullable=True)
    precio = Column(Float, default=0.0)
    url_video = Column(String, nullable=True)
    plantilla_credenciales = Column(String, nullable=True)
    
    categoria_obj = relationship("Categoria", back_populates="aplicaciones")
    propietario = relationship("User", back_populates="aplicaciones_desarrollador")
    pagos = relationship("Payment", back_populates="aplicacion")
    resenas = relationship("Review", back_populates="aplicacion")

class Review(Base):
    __tablename__ = "resenas"
    
    id = Column(Integer, primary_key=True, index=True)
    aplicacion_id = Column(Integer, ForeignKey("aplicaciones.id"))
    autor_id = Column(Integer, ForeignKey("usuarios.id"))
    calificacion = Column(Integer)
    comentario = Column(String)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    aplicacion = relationship("App", back_populates="resenas")
    autor = relationship("User", back_populates="resenas")

class Favorito(Base):
    __tablename__ = "favoritos"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    aplicacion_id = Column(Integer, ForeignKey("aplicaciones.id"))
    fecha = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    usuario = relationship("User", backref="favoritos")
    aplicacion = relationship("App", backref="favoritos")
