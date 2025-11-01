from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base

class Usuario(Base):
    __tablename__ = "Usuario"

    IdUsuario = Column(Integer, primary_key=True, index=True)
    Nombre = Column(String(100), nullable=False)
    Correo = Column(String(100), unique=True, nullable=False)
    Contrasena = Column(String(200), nullable=False)
    TipoUsuario = Column(String(20), nullable=False)
    Telefono = Column(String(20))  
    FechaRegistro = Column(DateTime, server_default=func.now())
