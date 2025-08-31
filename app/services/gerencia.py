from typing import List, Optional
from sqlalchemy.exc import IntegrityError
from ..db import SessionLocal
from ..models import Funcionario  # e demais modelos que você tiver

class Gerencia:
    def __init__(self):
        # a Session é gerenciada por scoped_session; não abra engine aqui
        pass

    def cadastrarFuncionario(self, **dados):
        session = SessionLocal()
        try:
            func = Funcionario(**dados)
            session.add(func)
            session.commit()
            session.refresh(func)
            return func
        except IntegrityError:
            session.rollback()
            raise
        finally:
            session.close()

    def listarFuncionarios(self):
        session = SessionLocal()
        try:
            return session.query(Funcionario).all()
        finally:
            session.close()

    def buscarFuncionario(self, id_: int) -> Optional[Funcionario]:
        session = SessionLocal()
        try:
            return session.get(Funcionario, id_)
        finally:
            session.close()

    def atualizarFuncionario(self, id_: int, **dados):
        session = SessionLocal()
        try:
            func = session.get(Funcionario, id_)
            if not func:
                return None
            for k, v in dados.items():
                setattr(func, k, v)
            session.commit()
            session.refresh(func)
            return func
        finally:
            session.close()

    def removerFuncionario(self, id_: int) -> bool:
        session = SessionLocal()
        try:
            func = session.get(Funcionario, id_)
            if not func:
                return False
            session.delete(func)
            session.commit()
            return True
        finally:
            session.close()
