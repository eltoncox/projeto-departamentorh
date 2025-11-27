from app.models.database import Database
from app.models.departamento import Departamento

class DepartamentoRepository:

    @staticmethod
    def get_all():
        db = Database()
        conn = None
        cursor = None
        try:
            conn = db.get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM departamentos"
            db.log_sql(query)
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            print(f"[ERRO] ao buscar departamentos: {e}")
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def get_by_id(id):
        db = Database()
        conn = None
        cursor = None
        try:
            conn = db.get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM departamentos WHERE id = %s"
            db.log_sql(query, (id,))
            cursor.execute(query, (id,))
            resultado = cursor.fetchone()
            if resultado:
                return Departamento(**resultado)
            return None
        except Exception as e:
            print(f"[ERRO] ao buscar departamento por ID: {e}")
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def save(departamento: Departamento):
        db = Database()
        conn = None
        cursor = None
        try:
            conn = db.get_connection()
            cursor = conn.cursor()
            if departamento.id:
                query = "UPDATE departamentos SET nome = %s WHERE id = %s"
                params = (departamento.nome, departamento.id)
            else:
                query = "INSERT INTO departamentos (nome) VALUES (%s)"
                params = (departamento.nome,)
            db.log_sql(query, params)
            cursor.execute(query, params)
            if not departamento.id:
                departamento.id = cursor.lastrowid
            conn.commit()
            return True
        except Exception as e:
            print(f"[ERRO] ao salvar departamento: {e}")
            if conn: conn.rollback()
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def delete(departamento: Departamento):
        db = Database()
        conn = None
        cursor = None
        try:
            conn = db.get_connection()
            cursor = conn.cursor()
            query = "DELETE FROM departamentos WHERE id = %s"
            params = (departamento.id,)
            db.log_sql(query, params)
            cursor.execute(query, params)
            conn.commit()
            return True
        except Exception as e:
            print(f"[ERRO] ao excluir departamento: {e}")
            if conn: conn.rollback()
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
