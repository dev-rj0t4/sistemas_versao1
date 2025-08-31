from .db import Base
from sqlalchemy import Column, Integer, String, Boolean

class Funcionario(Base):
    __tablename__ = "funcionarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    matricula = Column(String(20), unique=True, nullable=False)
    senha = Column(String(100), nullable=False)
    is_admin = Column(Boolean, default=False)
