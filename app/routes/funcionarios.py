from flask import Blueprint, jsonify, request
from ..services.gerencia import Gerencia

bp = Blueprint("funcionarios", __name__)
svc = Gerencia()

def to_dict(func):
    # ajuste os campos conforme seu modelo
    return {
        "id": func.id,
        "nome": func.nome,
        "email": func.email,
        "matricula": func.matricula,
        "is_admin": getattr(func, "is_admin", False),
    }

@bp.get("/")
def listar():
    itens = svc.listarFuncionarios()
    return jsonify([to_dict(f) for f in itens]), 200

@bp.post("/")
def criar():
    payload = request.get_json() or {}
    novo = svc.cadastrarFuncionario(**payload)
    return jsonify(to_dict(novo)), 201

@bp.get("/<int:id_>")
def obter(id_):
    f = svc.buscarFuncionario(id_)
    if not f:
        return jsonify({"error": "Não encontrado"}), 404
    return jsonify(to_dict(f)), 200

@bp.put("/<int:id_>")
def atualizar(id_):
    payload = request.get_json() or {}
    f = svc.atualizarFuncionario(id_, **payload)
    if not f:
        return jsonify({"error": "Não encontrado"}), 404
    return jsonify(to_dict(f)), 200

@bp.delete("/<int:id_>")
def deletar(id_):
    ok = svc.removerFuncionario(id_)
    if not ok:
        return jsonify({"error": "Não encontrado"}), 404
    return "", 204
