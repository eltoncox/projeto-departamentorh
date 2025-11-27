# app/services/FuncionarioService.py

from app.repositories.FuncionarioRepository import FuncionarioRepository
from app.services.endereco_service import EnderecoService # Importa o serviço de endereco
from app.models.database import Database

class FuncionarioService:
    def __init__(self):
        self.repository = FuncionarioRepository()
        self.endereco_service = EnderecoService() # Instancia o serviço de endereco
        self.db = Database()

    # Método antigo, adaptado para retornar o ID criado (mais útil)
    def criar_funcionario(self, data):
        """
        Cria um funcionário com ID de endereco já existente.
        """
        try:
            nome = data.get("nome")
            cargo_id = data.get("cargo_id")
            endereco_id = data.get("endereco_id")
            departamento_id = data.get("departamento_id")
            salario = data.get("salario")
            data_entrada = data.get("data_entrada")
            data_saida = data.get("data_saida") # Adicionando data_saida

            if not nome:
                raise ValueError("O campo 'nome' é obrigatório.")

            # Chamando o repository para criar, supondo que ele retorne o ID
            # O repository.create foi atualizado para aceitar todos os campos
            funcionario_id = self.repository.create(
                nome=nome,
                cargo_id=cargo_id,
                endereco_id=endereco_id,
                departamento_id=departamento_id,
                salario=salario,
                data_entrada=data_entrada,
                data_saida=data_saida
            )
            self.db.log_sql(
                f"INSERT INTO funcionarios (nome, cargo_id_fk, endereco_id_fk, departamento_id_fk, salario, data_entrada, data_saida) "
                f"VALUES ('{nome}', {cargo_id}, {endereco_id}, {departamento_id}, {salario}, '{data_entrada}', '{data_saida}');"
            )
            return funcionario_id # Retorna o ID do funcionário criado
        except Exception as e:
            self.db.log_sql(f"ERRO ao criar funcionário: {e}")
            raise Exception("Erro ao criar funcionário")

    # Novo método: Cria um endereço e depois um funcionário associado a ele
    def criar_funcionario_com_endereco(self, data):
        """
        Cria um novo endereço e depois um funcionário associado a esse endereço.
        Espera 'endereco' como uma chave no objeto 'data'.
        Ex: { "nome": "João", "salario": 5000, "data_entrada": "2023-10-27", "endereco": { "logradouro": "...", ... } }
        """
        try:
            # 1. Extrair dados do funcionário
            nome = data.get("nome")
            salario = data.get("salario")
            data_entrada = data.get("data_entrada")
            data_saida = data.get("data_saida") # Adicionando data_saida
            cargo_id = data.get("cargo_id")
            departamento_id = data.get("departamento_id")

            # 2. Extrair dados do endereço
            endereco_data = data.get("endereco")

            if not nome or not salario or not data_entrada or not endereco_data:
                 raise ValueError("Campos 'nome', 'salario', 'data_entrada' e 'endereco' são obrigatórios para criar um funcionário com endereço.")

            # 3. Usar o endereco_service para criar o endereco
            endereco_criado = self.endereco_service.criar_endereco(endereco_data)
            endereco_id = endereco_criado.id # Obtém o ID do endereco recém-criado

            # 4. Criar o funcionário com o ID do endereco e outros campos
            funcionario_id = self.repository.create(
                nome=nome,
                salario=salario,
                data_entrada=data_entrada,
                data_saida=data_saida, # Passando data_saida
                endereco_id=endereco_id,
                cargo_id=cargo_id, # Passando cargo_id
                departamento_id=departamento_id # Passando departamento_id
            )

            self.db.log_sql(f"Funcionário com ID {funcionario_id} criado e associado ao endereço com ID {endereco_id}.")
            return funcionario_id

        except ValueError as ve: # Captura erros de validação
            self.db.log_sql(f"Erro de validação: {ve}")
            raise ve # Re-raise para o controller tratar como 400
        except Exception as e:
            self.db.log_sql(f"ERRO: {e}")
            raise Exception(f"Erro ao criar funcionário e endereço: {e}")

    # Novo método: Lista funcionários com seus endereços (fazendo JOIN)
    def listar_funcionarios_com_endereco(self):
        """Retorna todos os funcionários com seus dados de endereço."""
        try:
            # Chama o repository para executar o JOIN
            funcionarios = self.repository.get_all_with_endereco()
            # O log do SQL "puro" é feito dentro do repository
            return funcionarios
        except Exception as e:
            self.db.log_sql(f"ERRO ao listar funcionários com endereço: {e}")
            raise Exception("Erro ao listar funcionários com endereço")

    # Novo método: Obtém um funcionário específico com seu endereço
    def obter_funcionario_com_endereco(self, id):
        """Retorna um funcionário específico com seus dados de endereço."""
        try:
            # Chama o repository para executar o JOIN com WHERE
            funcionario = self.repository.get_by_id_with_endereco(id)
            # O log do SQL "puro" é feito dentro do repository
            return funcionario
        except Exception as e:
            self.db.log_sql(f"ERRO ao obter funcionário com endereço: {e}")
            raise Exception("Erro ao obter funcionário com endereço")

    # Método antigo, mantido (talvez renomear para listar_funcionarios_sem_endereco)
    def listar_funcionarios(self):
        try:
            funcionarios = self.repository.get_all()
            self.db.log_sql("SELECT * FROM funcionarios;")
            return funcionarios
        except Exception as e:
            self.db.log_sql(f"ERRO ao listar funcionários: {e}")
            raise Exception("Erro ao listar funcionários")

    # NOVO MÉTODO: Atualiza um funcionário existente
    def atualizar_funcionario(self, id, nome, cargo_id=None, endereco_id=None, departamento_id=None, salario=None, data_entrada=None, data_saida=None):
        """
        Atualiza os dados de um funcionário existente chamando o repositório.
        """
        try:
            # Chama o método update do repositório
            # O repository.update já foi atualizado para aceitar todos os campos relevantes
            rows_affected = self.repository.update(
                id=id,
                nome=nome,
                cargo_id=cargo_id,
                endereco_id=endereco_id,
                departamento_id=departamento_id,
                salario=salario,
                data_entrada=data_entrada,
                data_saida=data_saida
            )
            self.db.log_sql(
                f"UPDATE funcionarios SET nome='{nome}', cargo_id_fk={cargo_id}, endereco_id_fk={endereco_id}, departamento_id_fk={departamento_id}, salario={salario}, data_entrada='{data_entrada}', data_saida='{data_saida}' WHERE id = {id};"
            )
            return rows_affected # Retorna o número de linhas afetadas
        except Exception as e:
            self.db.log_sql(f"ERRO ao atualizar funcionário: {e}")
            raise Exception(f"Erro ao atualizar funcionário: {e}")

    # NOVO MÉTODO: Deleta um funcionário existente
    def deletar_funcionario(self, id):
        """
        Deleta um funcionário pelo ID chamando o repositório.
        """
        try:
            # Chama o método delete do repositório
            rows_affected = self.repository.delete(id)
            self.db.log_sql(f"DELETE FROM funcionarios WHERE id = {id};")
            return rows_affected # Retorna o número de linhas afetadas
        except Exception as e:
            self.db.log_sql(f"ERRO ao deletar funcionário: {e}")
            raise Exception(f"Erro ao deletar funcionário: {e}")

