from app.models.database import Database

class FuncionarioRepository:

    def __init__(self):
        self.db = Database()

    def get_all(self):
        """Retorna todos os funcionários com seus cargos, departamentos e endereços."""
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT f.*,
                       c.nome AS cargo_nome,
                       d.nome AS departamento_nome,
                       e.logradouro,
                       e.cidade,
                       e.uf
                FROM funcionarios f
                LEFT JOIN cargos c ON f.cargo_id_fk = c.id
                LEFT JOIN departamentos d ON c.id_departamento_fk = d.id
                LEFT JOIN enderecos e ON f.endereco_id_fk = e.id
            """
            self.db.log_sql(query)
            cursor.execute(query)
            funcionarios = cursor.fetchall()
            return funcionarios
        except Exception as e:
            self.db.log_sql(f"ERRO em get_all: {e}")
            raise
        finally:
            cursor.close()
            conn.close()

    # Novo método: Retorna todos os funcionários juntamente com seus endereços.
    def get_all_with_endereco(self):
        """Retorna todos os funcionários e seus endereços usando JOIN."""
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT f.id, f.nome, f.cargo_id_fk, f.endereco_id_fk, f.departamento_id_fk,
                       e.logradouro, e.cidade, e.uf
                FROM funcionarios f
                JOIN enderecos e ON f.endereco_id_fk = e.id
            """
            self.db.log_sql(query)
            cursor.execute(query)
            funcionarios = cursor.fetchall()
            return funcionarios
        except Exception as e:
            self.db.log_sql(f"ERRO em get_all_with_endereco: {e}")
            raise
        finally:
            cursor.close()
            conn.close()


    def get_by_id(self, id):
        """Busca um funcionário pelo ID."""
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = "SELECT * FROM funcionarios WHERE id = %s"
            params = (id,)
            self.db.log_sql(query, params)
            cursor.execute(query, params)
            return cursor.fetchone()
        except Exception as e:
            self.db.log_sql(f"ERRO em get_by_id: {e}")
            raise
        finally:
            cursor.close()
            conn.close()

    # Novo método: Retorna um funcionário pelo ID juntamente com seu endereço.
    def get_by_id_with_endereco(self, id):
        """Busca um funcionário pelo ID e seu endereço usando JOIN."""
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT f.id, f.nome, f.cargo_id_fk, f.endereco_id_fk, f.departamento_id_fk,
                       e.logradouro, e.cidade, e.uf
                FROM funcionarios f
                JOIN enderecos e ON f.endereco_id_fk = e.id
                WHERE f.id = %s
            """
            params = (id,)
            self.db.log_sql(query, params)
            cursor.execute(query, params)
            return cursor.fetchone()
        except Exception as e:
            self.db.log_sql(f"ERRO em get_by_id_with_endereco: {e}")
            raise
        finally:
            cursor.close()
            conn.close()


    # Atualize o método create para aceitar os novos campos
    def create(self, nome, cargo_id=None, endereco_id=None, departamento_id=None, salario=None, data_entrada=None, data_saida=None):
        """Insere um novo funcionário no banco."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO funcionarios (nome, cargo_id_fk, endereco_id_fk, departamento_id_fk, salario, data_entrada, data_saida)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            params = (nome, cargo_id, endereco_id, departamento_id, salario, data_entrada, data_saida)
            self.db.log_sql(query, params)
            cursor.execute(query, params)
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            conn.rollback()
            self.db.log_sql(f"ERRO em create: {e}")
            raise
        finally:
            cursor.close()
            conn.close()

    # Atualize o método update para aceitar os novos campos
    def update(self, id, nome, cargo_id=None, endereco_id=None, departamento_id=None, salario=None, data_entrada=None, data_saida=None):
        """Atualiza os dados de um funcionário existente."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            # Monta a query dinamicamente com base nos campos fornecidos
            updates = []
            params = []
            if nome is not None:
                updates.append("nome = %s")
                params.append(nome)
            if cargo_id is not None:
                updates.append("cargo_id_fk = %s")
                params.append(cargo_id)
            if endereco_id is not None:
                updates.append("endereco_id_fk = %s")
                params.append(endereco_id)
            if departamento_id is not None:
                updates.append("departamento_id_fk = %s")
                params.append(departamento_id)
            if salario is not None:
                updates.append("salario = %s")
                params.append(salario)
            if data_entrada is not None:
                updates.append("data_entrada = %s")
                params.append(data_entrada)
            if data_saida is not None:
                updates.append("data_saida = %s")
                params.append(data_saida)

            if not updates:
                raise ValueError("Nenhum campo fornecido para atualização.")

            query = f"UPDATE funcionarios SET {', '.join(updates)} WHERE id = %s"
            params.append(id) # O ID é o último parâmetro da query

            self.db.log_sql(query, params)
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            conn.rollback()
            self.db.log_sql(f"ERRO em update: {e}")
            raise
        finally:
            cursor.close()
            conn.close()

    def delete(self, id):
        """Exclui um funcionário pelo ID."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            query = "DELETE FROM funcionarios WHERE id = %s"
            params = (id,)
            self.db.log_sql(query, params)
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            conn.rollback()
            self.db.log_sql(f"ERRO em delete: {e}")
            raise
        finally:
            cursor.close()
            conn.close()
