from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    activo = Column(Boolean, default=True)

    roles = relationship("UsuarioRol", back_populates="usuario")


class Rol(Base):
    __tablename__ = "roles"

    id_rol = Column(Integer, primary_key=True)
    nombre = Column(String, unique=True)
    usuarios = relationship("UsuarioRol", back_populates="rol")

class UsuarioRol(Base):
    __tablename__ = "usuario_rol"

    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"), primary_key=True)
    id_rol = Column(Integer, ForeignKey("roles.id_rol"), primary_key=True)

    usuario = relationship("Usuario", back_populates="roles")
    rol = relationship("Rol")
