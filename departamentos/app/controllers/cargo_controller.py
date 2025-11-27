from flask import Blueprint, jsonify, request
from app.services.cargo_service import CargoService
from app.models.database import Database  # Caminho corrigido

cargo_bp = Blueprint("cargo_bp", __name__)
cargo_service = CargoService()
db = Database()

# LISTAR TODOS OS CARGOS 
@cargo_bp.route("/cargos", methods=["GET"])
def listar_cargos():
    try:
        cargos = cargo_service.listar_cargos()
        db.log_sql("SELECT * FROM cargos;")
        return jsonify(cargos), 200
    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500


#  CRIAR CARGO 
@cargo_bp.route("/cargos", methods=["POST"])
def criar_cargo():
    try:
        data = request.json

        if not data or "nome" not in data or "id_departamento_fk" not in data:
            return jsonify({"erro": "Nome e id_departamento_fk são obrigatórios"}), 400

        cargo_service.criar_cargo(data)
        db.log_sql(f"INSERT INTO cargos (nome, id_departamento_fk) VALUES ({data});")
        return jsonify({"mensagem": "Cargo criado com sucesso"}), 201

    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500


# ATUALIZAR CARGO 
@cargo_bp.route("/cargos/<int:id>", methods=["PUT"])
def atualizar_cargo(id):
    try:
        data = request.json
        resultado = cargo_service.atualizar_cargo(id, data)

        if resultado:
            db.log_sql(f"UPDATE cargos SET nome='{data.get('nome')}', id_departamento_fk={data.get('id_departamento_fk')} WHERE id={id};")
            return jsonify({"mensagem": "Cargo atualizado com sucesso"}), 200

        return jsonify({"erro": "Cargo não encontrado"}), 404

    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500


# EXCLUIR CARGO 
@cargo_bp.route("/cargos/<int:id>", methods=["DELETE"])
def excluir_cargo(id):
    try:
        # Primeiro verifica se o cargo existe usando GET
        cargos = cargo_service.listar_cargos()
        cargo_existe = any(c['id'] == id for c in cargos)
        
        if not cargo_existe:
            return jsonify({"erro": "Cargo não encontrado"}), 404

        print(f"Tentando excluir cargo ID: {id}")
        
        # Tenta excluir usando o service
        resultado = cargo_service.excluir_cargo(id)
        
        if resultado:
            db.log_sql(f"DELETE FROM cargos WHERE id={id};")
            print(f"Cargo {id} excluído com sucesso")
            return jsonify({"mensagem": "Cargo excluído com sucesso"}), 200
        else:
            print(f"Falha ao excluir cargo {id}")
            return jsonify({"erro": "Falha ao excluir cargo"}), 500

    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        print(f"Erro ao excluir cargo: {e}")
        return jsonify({"erro": str(e)}), 500


# LISTAR CARGOS DE UM DEPARTAMENTO
@cargo_bp.route("/departamentos/<int:id>/cargos", methods=["GET"])
def listar_cargos_por_departamento(id):
    try:
        cargos = cargo_service.listar_cargos_por_departamento(id)
        db.log_sql(f"SELECT * FROM cargos WHERE id_departamento_fk = {id};")
        return jsonify(cargos), 200
    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500


# OBTER CARGO POR ID
@cargo_bp.route("/cargos/<int:id>", methods=["GET"])
def obter_cargo(id):
    try:
        cargos = cargo_service.listar_cargos()  # Pega todos os cargos
        cargo = next((c for c in cargos if c['id'] == id), None)
        
        if cargo:
            db.log_sql(f"SELECT * FROM cargos WHERE id = {id};")
            return jsonify(cargo), 200
        else:
            return jsonify({"erro": "Cargo não encontrado"}), 404
            
    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500