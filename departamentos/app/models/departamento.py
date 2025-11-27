from app.models.database import Database

class Departamento:
    def __init__(self, id=None, nome=None):
        self.id = id
        self.nome = nome
    
    @staticmethod
    def get_all():
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM departamentos"
        db.log_sql(query)
        
        cursor.execute(query)
        departamentos = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return departamentos
    
    @staticmethod
    def get_by_id(id):
        """Busca um departamento pelo ID"""
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM departamentos WHERE id = %s"
        params = (id,)
        db.log_sql(query, params)
        
        cursor.execute(query, params)
        resultado = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if resultado:
            return Departamento(id=resultado['id'], nome=resultado['nome'])
        return None
    
    def save(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if self.id:
            query = "UPDATE departamentos SET nome = %s WHERE id = %s"
            params = (self.nome, self.id)
        else:
            query = "INSERT INTO departamentos (nome) VALUES (%s)"
            params = (self.nome,)
        
        db.log_sql(query, params)
        cursor.execute(query, params)
        
        if not self.id:
            self.id = cursor.lastrowid
        
        conn.commit()
        cursor.close()
        conn.close()
    
    def delete(self):
        """Exclui o departamento do banco"""
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        query = "DELETE FROM departamentos WHERE id = %s"
        params = (self.id,)
        db.log_sql(query, params)
        
        cursor.execute(query, params)
        conn.commit()
        
        cursor.close()
        conn.close()