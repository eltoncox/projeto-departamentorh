from app.models.database import Database

class CargoService:
    def __init__(self):
        self.db = Database()

    def listar_cargos(self):
        return self.db.fetch_all("SELECT * FROM cargos")

    def criar_cargo(self, data):
        query = "INSERT INTO cargos (nome, id_departamento_fk) VALUES (%s, %s)"
        values = (data["nome"], data["id_departamento_fk"])
        return self.db.execute(query, values)

    def atualizar_cargo(self, id, data):
        query = "UPDATE cargos SET nome=%s, id_departamento_fk=%s WHERE id=%s"
        values = (data["nome"], data["id_departamento_fk"], id)
        return self.db.execute(query, values)

    def excluir_cargo(self, id):
        try:
            print(f"[CargoService] Iniciando exclusão do cargo ID: {id}")
            
            # Primeiro verifica se o cargo existe (usando fetch_all)
            cargo_existe = self.obter_cargo_por_id(id)
            print(f"[CargoService] Cargo existe: {cargo_existe}")
            
            if not cargo_existe:
                print(f"[CargoService] Cargo {id} não encontrado")
                return False
            
            # Se existe, executa o DELETE
            query = "DELETE FROM cargos WHERE id=%s"
            print(f"[CargoService] Executando DELETE...")
            
            result = self.db.execute(query, (id,))
            print(f"[CargoService] Resultado do execute: {result}")
            
            # Verifica se foi realmente excluído
            cargo_ainda_existe = self.obter_cargo_por_id(id)
            print(f"[CargoService] Cargo ainda existe após DELETE: {cargo_ainda_existe}")
            
            sucesso = not cargo_ainda_existe
            print(f"[CargoService] Exclusão bem sucedida: {sucesso}")
            
            return sucesso
                
        except Exception as e:
            print(f"[CargoService] Erro ao excluir cargo: {e}")
            return False

    def listar_cargos_por_departamento(self, departamento_id):
        query = "SELECT * FROM cargos WHERE id_departamento_fk=%s"
        return self.db.fetch_all(query, (departamento_id,))

    def obter_cargo_por_id(self, id):
        """Método auxiliar para verificar se um cargo existe - USANDO APENAS fetch_all"""
        try:
            # Usa fetch_all que já existe no Database
            query = "SELECT id FROM cargos WHERE id=%s"
            result = self.db.fetch_all(query, (id,))
            existe = len(result) > 0
            print(f"[CargoService] Verificação cargo {id}: {existe}")
            return existe
        except Exception as e:
            print(f"[CargoService] Erro ao verificar cargo {id}: {e}")
            return False

    def obter_cargo_detalhes(self, id):
        """Método para obter detalhes completos de um cargo"""
        try:
            query = "SELECT * FROM cargos WHERE id=%s"
            result = self.db.fetch_all(query, (id,))
            return result[0] if result else None
        except Exception as e:
            print(f"[CargoService] Erro ao obter detalhes do cargo {id}: {e}")
            return None