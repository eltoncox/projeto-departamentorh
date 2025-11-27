from app.repositories.EnderecoRepository import EnderecoRepository
from app.models.endereco import Endereco

class EnderecoService:
    
    @staticmethod
    def listar_todos():
        """Retorna todos os endereços cadastrados"""
        return EnderecoRepository.get_all()

    @staticmethod
    def buscar_por_id(id):
        """Busca um endereço pelo ID"""
        return EnderecoRepository.get_by_id(id)

    @staticmethod
    def criar_endereco(data):
        """Cria um novo endereço com base nos dados recebidos"""
        campos_obrigatorios = ['logradouro', 'numero', 'bairro', 'cidade', 'uf', 'cep']
        if not data or not all(campo in data for campo in campos_obrigatorios):
            raise ValueError(f"Campos obrigatórios: {', '.join(campos_obrigatorios)}")

        endereco = Endereco(
            logradouro=data['logradouro'],
            numero=data['numero'],
            complemento=data.get('complemento'),
            bairro=data['bairro'],
            cidade=data['cidade'],
            uf=data['uf'],
            cep=data['cep']
        )
        EnderecoRepository.save(endereco)
        return endereco

    @staticmethod
    def atualizar_endereco(id, data):
        """Atualiza um endereço existente"""
        endereco = EnderecoRepository.get_by_id(id)
        if not endereco:
            return None

        endereco.logradouro = data['logradouro']
        endereco.numero = data['numero']
        endereco.complemento = data.get('complemento')
        endereco.bairro = data['bairro']
        endereco.cidade = data['cidade']
        endereco.uf = data['uf']
        endereco.cep = data['cep']

        EnderecoRepository.save(endereco)
        return endereco

    @staticmethod
    def deletar_endereco(id):
        """Remove um endereço pelo ID"""
        endereco = EnderecoRepository.get_by_id(id)
        if not endereco:
            return False

        EnderecoRepository.delete(endereco)
        return True
