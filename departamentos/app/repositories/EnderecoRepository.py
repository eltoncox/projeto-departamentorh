from app.models.endereco import Endereco
from app.models.database import Database

class EnderecoRepository:

    @staticmethod
    def get_all():
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM enderecos"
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
        cursor.execute(query, (id,))
        resultado = cursor.fetchone()

        cursor.close()
        conn.close()

        if resultado:
            return Endereco(**resultado)
        return None

    @staticmethod
    def save(endereco: Endereco):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()

        if endereco.id:
            query = """
                UPDATE enderecos 
                SET logradouro = %s, numero = %s, complemento = %s,
                    bairro = %s, cidade = %s, uf = %s, cep = %s 
                WHERE id = %s
            """
            params = (
                endereco.logradouro, endereco.numero, endereco.complemento,
                endereco.bairro, endereco.cidade, endereco.uf,
                endereco.cep, endereco.id
            )
        else:
            query = """
                INSERT INTO enderecos 
                (logradouro, numero, complemento, bairro, cidade, uf, cep)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            params = (
                endereco.logradouro, endereco.numero, endereco.complemento,
                endereco.bairro, endereco.cidade, endereco.uf,
                endereco.cep
            )

        cursor.execute(query, params)

        if not endereco.id:
            endereco.id = cursor.lastrowid

        conn.commit()
        cursor.close()
        conn.close()
        return endereco.id

    @staticmethod
    def delete(id):
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()

        query = "DELETE FROM enderecos WHERE id = %s"
        cursor.execute(query, (id,))
        conn.commit()

        cursor.close()
        conn.close()
