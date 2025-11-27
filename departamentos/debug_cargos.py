from app.models.cargo import Cargo
from app.models.database import Database

print("=== DEBUG CARGOS ===")

# Teste 1: Conexão com banco
print("1. Testando conexão...")
db = Database()
conn = db.get_connection()
if conn:
    print(" Conexão OK")
    conn.close()
else:
    print(" Conexão falhou")
    exit()

# Teste 2: Query simples
print("2. Testando query simples...")
try:
    conn = db.get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT COUNT(*) as total FROM cargos")
    resultado = cursor.fetchone()
    print(f" Total de cargos no banco: {resultado['total']}")
    cursor.close()
    conn.close()
except Exception as e:
    print(f" Erro na contagem: {e}")

# Teste 3: Método get_all()
print("3. Testando Cargo.get_all()...")
try:
    cargos = Cargo.get_all()
    print(f" get_all() retornou: {len(cargos)} cargos")
    for cargo in cargos[:3]:  # Mostra apenas os 3 primeiros
        print(f"   - {cargo['id']}: {cargo['nome']}")
except Exception as e:
    print(f" Erro no get_all(): {e}")

print("=== FIM DO DEBUG ===")