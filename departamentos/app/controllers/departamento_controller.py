from flask import Blueprint, request, jsonify
from app.services.departamento_service import DepartamentoService

departamento_bp = Blueprint('departamento_bp', __name__)

# LISTAR TODOS
@departamento_bp.route('/departamentos', methods=['GET'])
def listar_departamentos():
    resultado = DepartamentoService.listar()
    return jsonify(resultado)

# BUSCAR POR ID 
@departamento_bp.route('/departamentos/<int:id>', methods=['GET'])
def buscar_departamento(id):
    resultado = DepartamentoService.buscar_por_id(id)
    if isinstance(resultado, tuple):
        return jsonify(resultado[0]), resultado[1]
    return jsonify({
        "id": resultado.id,
        "nome": resultado.nome
    })

# CRIAR 
@departamento_bp.route('/departamentos', methods=['POST'])
def criar_departamento():
    data = request.get_json()
    resultado = DepartamentoService.criar(data)
    if isinstance(resultado, tuple):
        return jsonify(resultado[0]), resultado[1]
    return jsonify(resultado)

# ATUALIZAR
@departamento_bp.route('/departamentos/<int:id>', methods=['PUT'])
def atualizar_departamento(id):
    data = request.get_json()
    resultado = DepartamentoService.atualizar(id, data)
    if isinstance(resultado, tuple):
        return jsonify(resultado[0]), resultado[1]
    return jsonify(resultado)

# EXCLUIR
@departamento_bp.route('/departamentos/<int:id>', methods=['DELETE'])
def excluir_departamento(id):
    resultado = DepartamentoService.excluir(id)
    if isinstance(resultado, tuple):
        return jsonify(resultado[0]), resultado[1]
    return jsonify(resultado)
