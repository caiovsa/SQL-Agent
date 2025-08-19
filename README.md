# Multi-Agent SQL Assistant

Um assistente SQL inteligente

### Comandos disponíveis:
- `info` - Informações do banco atual
- `sair` / `exit` - Encerra programa

### Exemplos de perguntas:
1. Adicione configuração em `config/settings.py`
2. Crie função helper em `utils/helpers.py`
3. Ajuste DEFAULT_DB_NAME em settings.py

### Modificar prompts dos agentes:nstalação
- `sair` / `exit` - Encerra programa

### Exemplos de perguntas:
```
Pergunta> Quantos funcionários temos na empresa?
Pergunta> Qual o salário médio por departamento?
Pergunta> Mostre os top 10 vendedores
```

##  Bancos Suportados

###  Locais (necessário instalação):entes especializados para analisar esquemas de banco de dados e executar consultas complexas!

## Estrutura do Projeto

```
├── main.py                   # Arquivo principal - Execute aqui!
├── config/
│   ├── __init__.py
│   └── settings.py           #  Configurações de tudao
├── database/
│   ├── __init__.py
│   └── connection.py         #  Gerenciamento de conexões
├── agents/
│   ├── __init__.py
│   ├── schema_analyzer.py    #  Agente de análise de schema
│   ├── query_executor.py     #  Agente executor de queries
│   └── sql_assistant.py      #  Classe principal
├── utils/
│   ├── __init__.py
│   └── helpers.py            #  Funções utilitárias
├── SQL_Agent.py              #  Arquivo original (mantido como backup)
└── README.md                 #  Esta documentação
```

## Características

- **Multi-Agente**: Dois agentes especializados trabalhando em conjunto
- **Análise de Schema**: Primeiro agente analisa a estrutura do banco
- **Execução de Queries**: Segundo agente gera e executa consultas SQL
- **Flexibilidade**: Suporta bancos locais e online (CTU)

## Instalação

### 1. Instale as dependências:

ESQUECI DE USAR POETRY! BOA SORTE PARA DEPOIS VER OQUE PRECISA =)

### 2. Configure o ambiente:

Crie um arquivo `.env` na raiz do projeto:
```
OPENAI_KEY=sua_chave_openai_aqui
```

### 3. Ajuste configurações (opcional):

Edite `config/settings.py` para:
- Configurar suas credenciais MySQL locais
- Escolher banco padrão (local ou CTU)
- Ajustar parâmetros dos agentes

## Como Usar

### Iniciar o sistema:
```bash
python3 main.py
```

### Exemplos de perguntas:
```
Pergunta> Quantos funcionários temos na empresa?
Pergunta> Qual o salário médio por departamento?
Pergunta> Mostre os top 10 vendedores
```

## Bancos Suportados

### Locais (necessário instalação (TEM OUTROS POR AI NA NET!)):
- **employees** - [Sakila Employee DB](https://dev.mysql.com/doc/employee/en/sakila-structure.html)
- **netflixdb** - [Netflix Database](https://github.com/lerocha/netflixdb)
- **Chinook** - [Chinook Database](https://github.com/lerocha/chinook-database)

### CTU Online (prontos para uso):
- **SalesDB** - Banco de vendas online
- Outros disponíveis em: [CTU Relational](https://relational.fel.cvut.cz/search)

## Configurações

### Arquivo `config/settings.py`:

```python
# Credenciais banco local
DB_USER = "sql_reader1:Strong*123"  # Ajuste para suas credenciais
```

## 🔍 Como Funciona

### Phase 1: Análise de Schema
O **SchemaAnalyzer** recebe sua pergunta e:
1. Lista todas as tabelas do banco
2. Analisa o esquema das tabelas relevantes
3. Identifica relacionamentos e chaves
4. Sugere a melhor estrutura para a consulta

### Phase 2: Execução de Query
O **QueryExecutor** recebe a análise e:
1. Gera consulta SQL otimizada
2. Executa a consulta no banco
3. Analisa os resultados
4. Fornece resposta em linguagem natural

## Resolução de Problemas

### Erro de conexão com banco:
- Verifique credenciais em `config/settings.py`
- Para bancos locais: certifique-se que MySQL está rodando
- Para bancos CTU: verifique conexão com internet

### Erro de API OpenAI:
- Verifique se `OPENAI_KEY` está no arquivo `.env`
- Confirme que a chave é válida e tem créditos

### Importações não encontradas:
- Reinstale as dependências com os comandos pip acima
- Verifique se está no ambiente virtual correto

## Personalização

### Adicionar novo banco:
1. Adicione configuração em `config/settings.py`
2. Crie função helper em `utils/helpers.py`
3. Ajuste DEFAULT_DB_NAME em settings.py

### Modificar prompts dos agentes:
- Edite prompts em `agents/schema_analyzer.py`
- Edite prompts em `agents/query_executor.py`
- Ajuste parâmetros de iteração em `config/settings.py`

## Notas Importantes

> **LEMBRE QUE ESTA BOMBA PODE FAZER ALTERACOES NO SEU DB!**  
> EU CRIEI UM USUARIO SO PARA ISSO!!!

- Sistema configurado apenas para consultas SELECT (seguro)
- Recomendado usar usuário específico para leitura
- Bancos CTU são somente leitura (mais seguros)