# Sistema de Gestão de Funcionários e Departamentos
Este projeto é uma API REST em Python (Flask) para gerenciar:

Departamentos
Cargos (vinculados a departamentos)
Funcionários (com cargo, departamento e endereço associado)
Foi construído com foco em clareza, segurança, escalabilidade e boas práticas de arquitetura — ideal para aprendizado profundo, prototipagem ou integração em sistemas reais.

# Funcionalidades
# Departamentos

Criar, listar, atualizar e excluir
Cada departamento pode ter vários cargos
# Cargos

Vinculados a um departamento
Listar todos os cargos de um departamento específico
Listar todos os cargos do sistema
# Funcionários (centralizados e completos)

Nome, data de entrada/saída, salário
Vinculado a um cargo e um endereço
Vinculado ao departamento (via cargo)
Não há endpoint separado para endereços — eles são gerenciados exclusivamente dentro do contexto do funcionário
# Relacionamentos inteligentes (JOINs integrados)
Ao buscar um funcionário, você recebe automaticamente:

Nome do cargo
Nome do departamento
Endereço completo: logradouro, número, bairro, cidade, UF, CEP
# Todas as operações de endereço são feitas de forma transparente:
Ao criar um funcionário, você envia os dados do endereço no mesmo payload — o sistema cria o endereço e vincula automaticamente.
Ao listar funcionários, os dados do endereço vêm junto sem necessidade de chamadas adicionais. 

# Operações completas (CRUD)

GET /funcionarios → Lista todos os funcionários com endereço
GET /funcionarios/{id} → Busca um funcionário específico com endereço
POST /funcionarios → Cria funcionário + endereço em uma única requisição
PUT /funcionarios/{id} → Atualiza funcionário (incluindo endereço, se fornecido)
DELETE /funcionarios/{id} → Exclui funcionário e seu endereço associado
# Endereços não podem ser criados, atualizados ou excluídos isoladamente — são sempre gerenciados como parte de um funcionário. 

# Tecnologias
Python 3.x
Flask (framework web para APIs REST)
MySQL (SGBD relacional)
mysql-connector-python (conexão segura e eficiente)
python-dotenv (gerenciamento de variáveis de ambiente)
Excalidraw (modelagem visual dos modelos de dados — Departamento, Cargo, Funcionário)
