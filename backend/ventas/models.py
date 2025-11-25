"""
DOMINIO: VENTAS
Modelos relacionados con pagos y compras
"""

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import Base

class Payment(Base):
    __tablename__ = "pagos"
    
    id = Column(Integer, primary_key=True, index=True)
    aplicacion_id = Column(Integer, ForeignKey("aplicaciones.id"))
    comprador_id = Column(Integer, ForeignKey("usuarios.id"))
    estado = Column(String, default="confirmado")
    codigo_qr = Column(String)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    credenciales = Column(String, nullable=True)
    
    # Relaciones
    aplicacion = relationship("App", back_populates="pagos")
    comprador = relationship("User", back_populates="compras")
