import mysql.connector
import os
from app.config import Config

class Database:
    def __init__(self):
        self.config = Config()
        self.debug_sql = os.getenv('DEBUG_SQL', 'false').lower() == 'true'
    
    def log_sql(self, query, params=None):
        """Função para logar queries SQL no console"""
        if self.debug_sql:
            sql_log = f"SQL: {query}"
            if params:
                sql_log += f" | Parâmetros: {params}"
            print(sql_log)
    
    def get_connection(self, use_database=True):
        """Cria e retorna uma conexão com o banco MySQL"""
        try:
            if use_database:
                conn = mysql.connector.connect(
                    host=self.config.MYSQL_HOST,
                    user=self.config.MYSQL_USER,
                    password=self.config.MYSQL_PASSWORD,
                    database=self.config.MYSQL_DATABASE,
                    port=self.config.MYSQL_PORT
                )
            else:
                # Conexão sem database específico (para criar o banco)
                conn = mysql.connector.connect(
                    host=self.config.MYSQL_HOST,
                    user=self.config.MYSQL_USER,
                    password=self.config.MYSQL_PASSWORD,
                    port=self.config.MYSQL_PORT
                )
            
            if self.debug_sql:
                print("Conexão com banco estabelecida")
            return conn
                
        except mysql.connector.Error as e:
            print(f"Erro ao conectar com o banco: {e}")
            return None
    
    def create_database(self):
        """Cria o banco de dados se não existir"""
        try:
            conn = self.get_connection(use_database=False)
            if conn:
                cursor = conn.cursor()
                query = f"CREATE DATABASE IF NOT EXISTS {self.config.MYSQL_DATABASE}"
                self.log_sql(query)
                cursor.execute(query)
                print(f"Banco de dados '{self.config.MYSQL_DATABASE}' criado/verificado!")
                cursor.close()
                conn.close()
                return True
        except mysql.connector.Error as e:
            print(f"Erro ao criar banco: {e}")
            return False
    
    def create_tables(self):
        """Cria as tabelas no banco"""
        try:
            # Primeiro cria o banco
            if not self.create_database():
                return False
            
            # Agora cria as tabelas
            with open('script.sql', 'r', encoding='utf-8') as file:
                sql_script = file.read()
            
            conn = self.get_connection()
            if conn:
                cursor = conn.cursor()
                
                # Executar cada comando SQL separadamente
                statements = sql_script.split(';')
                for statement in statements:
                    if statement.strip() and not statement.strip().upper().startswith('CREATE DATABASE'):
                        try:
                            self.log_sql(statement)
                            cursor.execute(statement)
                            print(f"Comando executado: {statement[:50]}...")
                        except mysql.connector.Error as e:
                            print(f"⚠️ Erro executando: {statement[:50]}... - {e}")
                
                conn.commit()
                cursor.close()
                conn.close()
                print("Tabelas criadas com sucesso!")
                return True
        except Exception as e:
            print(f"Erro ao criar tabelas: {e}")
            return False
    
    def tables_exist(self):
        """Verifica se as tabelas já existem"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = """
                SELECT COUNT(*) FROM information_schema.tables 
                WHERE table_schema = %s AND table_name IN ('departamentos', 'cargos', 'enderecos', 'funcionarios')
            """
            params = (self.config.MYSQL_DATABASE,)
            
            self.log_sql(query, params)
            cursor.execute(query, params)
            
            count = cursor.fetchone()[0]
            cursor.close()
            conn.close()
            
            return count == 4  # Todas as 4 tabelas existem
            
        except mysql.connector.Error as e:
            print(f"Erro ao verificar tabelas: {e}")
            return False

    # =========================================================
    # MÉTODOS UTILITÁRIOS (para SELECT e INSERT/UPDATE/DELETE)
    # =========================================================

    def fetch_all(self, query, params=None):
        """Executa um SELECT e retorna todos os registros"""
        conn = self.get_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)
        try:
            self.log_sql(query, params)
            cursor.execute(query, params or ())
            resultados = cursor.fetchall()
            return resultados
        except mysql.connector.Error as e:
            print(f"Erro ao executar SELECT: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def execute(self, query, params=None):
        """Executa INSERT, UPDATE ou DELETE e retorna True/False"""
        conn = self.get_connection()
        if not conn:
            return False

        cursor = conn.cursor()
        try:
            self.log_sql(query, params)
            cursor.execute(query, params or ())
            conn.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Erro ao executar comando: {e}")
            conn.rollback()
            return False
        finally:
            cursor.close()
            conn.close()
