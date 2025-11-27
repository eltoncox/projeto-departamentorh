from app.models.departamento import Departamento
from app.repositories.departamento_repository import DepartamentoRepository

class DepartamentoService:

    @staticmethod
    def listar():
        try:
            return DepartamentoRepository.get_all()
        except Exception as e:
            return {"error": f"Erro ao listar departamentos: {e}"}, 500

    @staticmethod
    def buscar_por_id(id):
        try:
            departamento = DepartamentoRepository.get_by_id(id)
            if not departamento:
                return {"error": "Departamento não encontrado"}, 404
            return departamento
        except Exception as e:
            return {"error": f"Erro ao buscar departamento: {e}"}, 500

    @staticmethod
    def criar(data):
        if not data or 'nome' not in data:
            return {"error": "Nome é obrigatório"}, 400
        try:
            departamento = Departamento(nome=data['nome'])
            sucesso = DepartamentoRepository.save(departamento)
            if sucesso:
                return {"message": "Departamento criado com sucesso!", "id": departamento.id}
            else:
                return {"error": "Falha ao criar departamento"}, 500
        except Exception as e:
            return {"error": f"Erro ao criar departamento: {e}"}, 500

    @staticmethod
    def atualizar(id, data):
        if not data or 'nome' not in data:
            return {"error": "Nome é obrigatório"}, 400
        try:
            departamento = DepartamentoRepository.get_by_id(id)
            if not departamento:
                return {"error": "Departamento não encontrado"}, 404
            departamento.nome = data['nome']
            sucesso = DepartamentoRepository.save(departamento)
            if sucesso:
                return {"message": "Departamento atualizado com sucesso!"}
            else:
                return {"error": "Falha ao atualizar departamento"}, 500
        except Exception as e:
            return {"error": f"Erro ao atualizar departamento: {e}"}, 500

    @staticmethod
    def excluir(id):
        try:
            departamento = DepartamentoRepository.get_by_id(id)
            if not departamento:
                return {"error": "Departamento não encontrado"}, 404
            sucesso = DepartamentoRepository.delete(departamento)
            if sucesso:
                return {"message": "Departamento excluído com sucesso!"}
            else:
                return {"error": "Falha ao excluir departamento"}, 500
        except Exception as e:
            return {"error": f"Erro ao excluir departamento: {e}"}, 500
