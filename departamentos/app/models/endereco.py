from app.models.database import Database

class Endereco:
    def __init__(self, id=None, logradouro=None, numero=None, complemento=None, 
                 bairro=None, cidade=None, uf=None, cep=None):
        self.id = id
        self.logradouro = logradouro
        self.numero = numero
        self.complemento = complemento
        self.bairro = bairro
        self.cidade = cidade
        self.uf = uf
        self.cep = cep
    
    @staticmethod
    def get_all():
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM enderecos"
        db.log_sql(query)
        
        cursor.execute(query)
        enderecos = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return enderecos
    
    @staticmethod
    def get_by_id(id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM enderecos WHERE id = %s"
        params = (id,)
        db.log_sql(query, params)
        
        cursor.execute(query, params)
        resultado = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if resultado:
            return Endereco(
                id=resultado['id'],
                logradouro=resultado['logradouro'],
                numero=resultado['numero'],
                complemento=resultado['complemento'],
                bairro=resultado['bairro'],
                cidade=resultado['cidade'],
                uf=resultado['uf'],
                cep=resultado['cep']
            )
        return None
    
    def save(self):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        
        if self.id:
            query = """
                UPDATE enderecos 
                SET logradouro = %s, numero = %s, complemento = %s, 
                    bairro = %s, cidade = %s, uf = %s, cep = %s 
                WHERE id = %s
            """
            params = (self.logradouro, self.numero, self.complemento, 
                     self.bairro, self.cidade, self.uf, self.cep, self.id)
        else:
            query = """
                INSERT INTO enderecos 
                (logradouro, numero, complemento, bairro, cidade, uf, cep) 
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            params = (self.logradouro, self.numero, self.complemento, 
                     self.bairro, self.cidade, self.uf, self.cep)
        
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
        
        query = "DELETE FROM enderecos WHERE id = %s"
        params = (self.id,)
        db.log_sql(query, params)
        
        cursor.execute(query, params)
        conn.commit()
        
        cursor.close()
        conn.close()