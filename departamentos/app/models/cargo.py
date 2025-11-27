from app.models.database import Database

class Cargo:
    def __init__(self, id=None, nome=None, id_departamento_fk=None):
        self.id = id
        self.nome = nome
        self.id_departamento_fk = id_departamento_fk
    
    @staticmethod
    def get_all():
        db = Database()  #  CORRIGIDO - agora está indentado corretamente
        conn = db.get_connection()
        if not conn:
            print(" Não foi possível conectar ao banco")
            return []
            
        cursor = conn.cursor(dictionary=True)
        
        try:
            # Use LEFT JOIN em vez de INNER JOIN para evitar problemas
            query = """
                SELECT c.id, c.nome, c.id_departamento_fk, 
                       COALESCE(d.nome, 'Sem Departamento') as departamento_nome 
                FROM cargos c 
                LEFT JOIN departamentos d ON c.id_departamento_fk = d.id
                ORDER BY c.id
            """
            db.log_sql(query)
            
            print(" Executando query de cargos...")
            cursor.execute(query)
            cargos = cursor.fetchall()
            
            print(f" Cargos carregados: {len(cargos)} registros")
            return cargos
            
        except Exception as e:
            print(f" Erro ao carregar cargos: {e}")
            # Fallback: retorna pelo menos os dados básicos
            try:
                query_fallback = "SELECT id, nome, id_departamento_fk FROM cargos"
                cursor.execute(query_fallback)
                cargos_fallback = cursor.fetchall()
                print(f" Fallback executado: {len(cargos_fallback)} cargos")
                return cargos_fallback
            except Exception as e2:
                print(f" Erro no fallback: {e2}")
                return []
        finally:
            cursor.close()
            conn.close()
    
    @staticmethod
    def get_by_id(id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT c.*, d.nome as departamento_nome 
            FROM cargos c 
            INNER JOIN departamentos d ON c.id_departamento_fk = d.id 
            WHERE c.id = %s
        """
        params = (id,)
        db.log_sql(query, params)
        
        cursor.execute(query, params)
        resultado = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if resultado:
            return Cargo(
                id=resultado['id'], 
                nome=resultado['nome'], 
                id_departamento_fk=resultado['id_departamento_fk']
            )
        return None
    
    @staticmethod
    def get_by_departamento(id_departamento):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM cargos WHERE id_departamento_fk = %s"
        params = (id_departamento,)
        db.log_sql(query, params)
        
        cursor.execute(query, params)
        cargos = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return cargos
    
    def save(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if self.id:
            query = "UPDATE cargos SET nome = %s, id_departamento_fk = %s WHERE id = %s"
            params = (self.nome, self.id_departamento_fk, self.id)
        else:
            query = "INSERT INTO cargos (nome, id_departamento_fk) VALUES (%s, %s)"
            params = (self.nome, self.id_departamento_fk)
        
        db.log_sql(query, params)
        cursor.execute(query, params)
        
        if not self.id:
            self.id = cursor.lastrowid
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def delete(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        query = "DELETE FROM cargos WHERE id = %s"
        params = (self.id,)
        db.log_sql(query, params)
        
        cursor.execute(query, params)
        conn.commit()
        
        cursor.close()
        conn.close()