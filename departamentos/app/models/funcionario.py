# app/models/funcionario.py

from app.models.database import Database
# Importar o repositório para delegar as operações de JOIN
from app.repositories.FuncionarioRepository import FuncionarioRepository

class Funcionario:
    def __init__(self, id=None, nome=None, data_entrada=None, data_saida=None,
                 salario=None, cargo_id_fk=None, endereco_id_fk=None, departamento_id_fk=None):
        # Adicionado departamento_id_fk ao construtor
        self.id = id
        self.nome = nome
        self.data_entrada = data_entrada
        self.data_saida = data_saida
        self.salario = salario
        self.cargo_id_fk = cargo_id_fk
        self.endereco_id_fk = endereco_id_fk
        self.departamento_id_fk = departamento_id_fk # Novo campo

    @staticmethod
    def get_all():
        """Busca todos os funcionários apenas da tabela funcionarios."""
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM funcionarios"
        db.log_sql(query)

        cursor.execute(query)
        funcionarios_data = cursor.fetchall()

        cursor.close()
        conn.close()

        # Cria instâncias da classe Funcionario a partir dos dados brutos
        return [Funcionario(**f) for f in funcionarios_data]

    @staticmethod
    def get_by_id(id):
        """Busca um funcionário pelo ID na tabela funcionarios."""
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM funcionarios WHERE id = %s"
        params = (id,)
        db.log_sql(query, params)

        cursor.execute(query, params)
        resultado = cursor.fetchone()

        cursor.close()
        conn.close()

        if resultado:
            return Funcionario(
                id=resultado['id'],
                nome=resultado['nome'],
                data_entrada=resultado['data_entrada'],
                data_saida=resultado['data_saida'],
                salario=resultado['salario'],
                cargo_id_fk=resultado['cargo_id_fk'],
                endereco_id_fk=resultado['endereco_id_fk'],
                departamento_id_fk=resultado['departamento_id_fk'] # Novo campo
            )
        return None

    @staticmethod
    def get_all_with_endereco():
        """
        Busca todos os funcionários e seus endereços usando JOIN.
        Delega a lógica para o repositório.
        """
        repo = FuncionarioRepository()
        return repo.get_all_with_endereco()

    @staticmethod
    def get_by_id_with_endereco(id):
        """
        Busca um funcionário pelo ID e seu endereço usando JOIN.
        Delega a lógica para o repositório.
        """
        repo = FuncionarioRepository()
        return repo.get_by_id_with_endereco(id)


    def save(self):
        """Salva ou atualiza o funcionário no banco de dados."""
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()

        if self.id:
            # Atualizar
            query = """
                UPDATE funcionarios
                SET nome = %s, data_entrada = %s, data_saida = %s,
                    salario = %s, cargo_id_fk = %s, endereco_id_fk = %s, departamento_id_fk = %s
                WHERE id = %s
            """
            params = (self.nome, self.data_entrada, self.data_saida,
                     self.salario, self.cargo_id_fk, self.endereco_id_fk, self.departamento_id_fk, self.id)
        else:
            # Inserir
            query = """
                INSERT INTO funcionarios
                (nome, data_entrada, data_saida, salario, cargo_id_fk, endereco_id_fk, departamento_id_fk)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            params = (self.nome, self.data_entrada, self.data_saida,
                     self.salario, self.cargo_id_fk, self.endereco_id_fk, self.departamento_id_fk)

        db.log_sql(query, params)
        cursor.execute(query, params)

        if not self.id:
            self.id = cursor.lastrowid

        conn.commit()
        cursor.close()
        conn.close()

    def delete(self):
        """Exclui o funcionário do banco de dados."""
        if not self.id:
            raise ValueError("Não é possível excluir um funcionário que ainda não foi salvo (ID é None).")

        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()

        query = "DELETE FROM funcionarios WHERE id = %s"
        params = (self.id,)
        db.log_sql(query, params)

        cursor.execute(query, params)
        rows_affected = cursor.rowcount

        conn.commit()
        cursor.close()
        conn.close()

        return rows_affected
