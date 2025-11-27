from flask import Flask, jsonify
from app.controllers.cargo_controller import cargo_bp

from app.controllers.funcionario_controller import funcionario_bp
from app.controllers.departamento_controller import departamento_bp
from app.models.database import Database
from datetime import datetime

app = Flask(__name__)

# Registrando todos os blueprints
app.register_blueprint(cargo_bp)

app.register_blueprint(funcionario_bp)
app.register_blueprint(departamento_bp)

# Variável global para controlar se as tabelas já foram criadas
tabelas_criadas = False

@app.before_request
def create_tables_once():
    """Cria as tabelas apenas uma vez, antes do primeiro request"""
    global tabelas_criadas
    if not tabelas_criadas:
        db = Database()
        if not db.tables_exist():
            db.create_tables()
            print("Tabelas criadas com sucesso!")
        else:
            print("Tabelas já existem!")
        tabelas_criadas = True

@app.route('/')
def home():
    """Rota inicial da API"""
    return jsonify({
        "message": "Sistema de Departamentos API", 
        "status": "online",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/health')
def health_check():
    """Rota para verificar se o banco usado na aplicação esta funcionando"""
    try:
        db = Database()
        conn = db.get_connection()
        if conn:
            conn.close()
            return jsonify({
                "status": "healthy",
                "database": "connected",
                "timestamp": datetime.now().isoformat()
            })
    except Exception as e:
        return jsonify({
            "status": "unhealthy", 
            "database": "disconnected",
            "error": str(e)
        }), 500

@app.route('/debug/routes')
def debug_routes():
    """Rota para debug - mostra todas as rotas registradas"""
    routes = []
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static':  # Ignora rotas estáticas
            routes.append({
                'endpoint': rule.endpoint,
                'methods': list(rule.methods),
                'path': str(rule)
            })
    return jsonify(routes)

if __name__ == "__main__":
    print("Iniciando aplicação Flask...")
    print("Blueprints registrados:")
    print("   - /cargos") 
    print("   - /funcionarios")
    print("   - /departamentos")
    print("Servidor rodando em: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)