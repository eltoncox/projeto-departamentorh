# app/controllers/funcionario_controller.py

from flask import Blueprint, jsonify, request
from app.services.FuncionarioService import FuncionarioService
from app.models.database import Database

funcionario_bp = Blueprint("funcionario_bp", __name__)
funcionario_service = FuncionarioService()
db = Database()

# Rota para listar todos os funcionários com seus endereços
@funcionario_bp.route("/funcionarios", methods=["GET"])
def listar_funcionarios():
    try:
        # Chamando o novo método no service que faz JOIN
        funcionarios = funcionario_service.listar_funcionarios_com_endereco()
        # Log do SQL "puro" que será executado (ou já foi executado pelo repository)
        # O log detalhado agora é feito dentro do repository
        db.log_sql("SELECT f.id, f.nome, f.salario, f.data_entrada, f.data_saida, e.logradouro, e.cidade, e.uf FROM funcionarios f JOIN enderecos e ON f.endereco_id_fk = e.id;")
        return jsonify(funcionarios), 200
    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500

# Rota para criar um funcionário e seu endereço associado
@funcionario_bp.route("/funcionarios", methods=["POST"])
def criar_funcionario():
    try:
        data = request.json
        # Chamando o novo método no service que cria endereco e funcionario
        funcionario_id = funcionario_service.criar_funcionario_com_endereco(data)
        # Log mais representativo do que foi feito
        nome = data.get("nome", "N/A")
        db.log_sql(f"Novo funcionário '{nome}' e seu endereço criados.")
        return jsonify({
            "mensagem": "Funcionário e Endereço criados com sucesso",
            "id": funcionario_id
        }), 201
    except ValueError as ve: # Captura erros de validação de dados
        return jsonify({"erro": str(ve)}), 400
    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500

# Rota para obter um funcionário específico com seu endereço
@funcionario_bp.route("/funcionarios/<int:id>", methods=["GET"])
def obter_funcionario(id):
    try:
        # Chamando o novo método no service
        funcionario = funcionario_service.obter_funcionario_com_endereco(id)
        if not funcionario:
            return jsonify({"erro": "Funcionário não encontrado"}), 404

        # Log do SQL "puro" executado
        # O log detalhado agora é feito dentro do repository
        db.log_sql(f"SELECT f.id, f.nome, f.salario, f.data_entrada, f.data_saida, e.logradouro, e.cidade, e.uf FROM funcionarios f JOIN enderecos e ON f.endereco_id_fk = e.id WHERE f.id = {id};")
        return jsonify(funcionario), 200
    except Exception as e:
        db.log_sql(f"ERRO: {e}")
        return jsonify({"erro": str(e)}), 500

# NOVA ROTA: Atualizar um funcionário existente
@funcionario_bp.route("/funcionarios/<int:id>", methods=["PUT"])
def atualizar_funcionario(id):
    try:
        data = request.json

        # Chamando o método no service para atualizar
        # Supondo que você tenha um método atualizar_funcionario_no_service que chama o repository.update
        # IMPORTANTE: Este exemplo atualiza apenas os campos diretamente na tabela funcionarios.
        # Para atualizar o endereço associado, a lógica seria mais complexa e você precisaria
        # implementar um novo método no service e repository (por exemplo, atualizar_funcionario_com_endereco).
        # Este exemplo atualiza os campos principais do funcionário.
        nome = data.get("nome")
        cargo_id = data.get("cargo_id")
        endereco_id = data.get("endereco_id") # Pode atualizar o ID do endereço
        departamento_id = data.get("departamento_id") # Pode atualizar o ID do departamento
        salario = data.get("salario")
        data_entrada = data.get("data_entrada")
        data_saida = data.get("data_saida")

        # Chama o service (você precisa garantir que o service tenha um método que chame repository.update)
        # Por simplicidade, chamando diretamente o service que encapsula o repository.update
        rows_affected = funcionario_service.atualizar_funcionario(id, nome, cargo_id, endereco_id, departamento_id, salario, data_entrada, data_saida)

        if rows_affected > 0:
            db.log_sql(f"Funcionário com ID {id} atualizado.")
            return jsonify({"mensagem": "Funcionário atualizado com sucesso"}), 200
        else:
            # Nenhum registro foi afetado, provavelmente o ID não existe
            return jsonify({"erro": "Funcionário não encontrado"}), 404

    except ValueError as ve:
        return jsonify({"erro": str(ve)}), 400
    except Exception as e:
        db.log_sql(f"ERRO ao atualizar funcionário: {e}")
        return jsonify({"erro": str(e)}), 500

# NOVA ROTA: Excluir um funcionário existente
@funcionario_bp.route("/funcionarios/<int:id>", methods=["DELETE"])
def deletar_funcionario(id):
    try:
        # Chamando o método no service para deletar
        # Supondo que você tenha um método deletar_funcionario_no_service que chama o repository.delete
        # Por simplicidade, chamando diretamente o service que encapsula o repository.delete
        rows_affected = funcionario_service.deletar_funcionario(id)

        if rows_affected > 0:
            db.log_sql(f"Funcionário com ID {id} deletado.")
            return jsonify({"mensagem": "Funcionário deletado com sucesso"}), 200
        else:
            # Nenhum registro foi afetado, provavelmente o ID não existe
            return jsonify({"erro": "Funcionário não encontrado"}), 404

    except Exception as e:
        db.log_sql(f"ERRO ao deletar funcionário: {e}")
        return jsonify({"erro": str(e)}), 500
