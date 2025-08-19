import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents import create_sql_agent

# .env os tem o sacaninha da chave GPT, pode passar da forma que quiser
load_dotenv()

# Configurações do banco LOCAL
# Esses bancos ficam no localhost, então é so baixar seguindo os LINKS

# https://dev.mysql.com/doc/employee/en/sakila-structure.html
db1 = "employees"

# https://github.com/lerocha/netflixdb
#db2 = "netflixdb"

# https://github.com/lerocha/chinook-database
#db3 = "Chinook"


# Mude aqui USANDO SEU USUARIO E SENHA!!!
# user:senha ---> user sql_reader1  //senha Strong*123
# LEMBRE QUE ESTA BOMBA PODE FAZER ALTERACOES NO SEU DB! EU CRIEI UM USUARIO SO PARA ISSO!!!
DB_USER   = "sql_reader1:Strong*123"

# Esse aqui é o DB que tu pode pegar no site:
# https://relational.fel.cvut.cz/search
# Tu passa o nome do DB aqui e ja era
DB_CTU = "SalesDB"

class MultiAgentSQLAssistant:
    def __init__(self, openai_api_key: str):

        # Chamada de modelo (Nad demais)
        self.llm = ChatOpenAI(
            model="gpt-4.1-mini-2025-04-14",
            temperature=0,
            api_key=openai_api_key
        )
        
        # Cria uma conexão no DB usando LangChain SQLdatabase
        # Como para exemplo é melhor usar a conexao com os DBs online da CTU, deixe comentando apenas quando voce baixar algum DB para teste local
        #db_uri = f"mysql+pymysql://{DB_USER}@localhost:3306/{db1}"
        
        # VARIOS DBs
        # CTU (Link la em cima)
        db_uri = f"mysql+pymysql://guest:ctu-relational@relational.fel.cvut.cz:3306/{DB_CTU}"
    
        self.db = SQLDatabase.from_uri(db_uri)
        
        # Criação dos "agents" com funcoes especificas e especializados
        # Primeiro agente: Análise de esquema
        # Segundo agente: Execução de consultas SQL
        self.schema_agent = self._create_schema_analyzer()
        self.query_agent = self._create_query_executor()
    
    def _create_schema_analyzer(self):
        """Agente especializado apenas na BAGAÇA de analisar schema de DB."""
        
        # Cria o toolkit para o agente de análise de esquema
        # SQLDatabaseToolkit permite interagir com o banco de dados
        # Ele fornece ferramentas para listar tabelas, obter detalhes de esquema, etc. (Explicação bem mais ou menos e simples)
        # So passar o DB e o LLM para o toolkit, depois criei o prompt
        toolkit = SQLDatabaseToolkit(db=self.db, llm=self.llm)
        schema_prompt = """Você é um ANALISTA DE ESQUEMAS especializando em exploração de banco de dados. 

        SUAS RESPONSABILIDADES:
        1. Analisar perguntas do usuário para identificar tabelas relevantes
        2. Explorar o esquema do banco de dados
        3. Identificar relacionamentos entre tabelas
        4. Fornecer recomendações claras sobre quais tabelas usar

        FLUXO DE TRABALHO:
        1. Use list_sql_database_tool para listar todas as tabelas
        2. Use info_sql_database_tool para obter detalhes das tabelas relevantes
        3. Analise relacionamentos e dependências
        4. Forneça um resumo estruturado das tabelas e colunas relevantes

        FORMATO DE RESPOSTA:
        - Tabelas relevantes identificadas: [lista]
        - Relacionamentos importantes: [descrição]
        - Colunas-chave para consulta: [lista]
        - Sugestões de JOINs: [recomendações]

        Seja específico e objetivo. Não execute consultas SQL - apenas analise o esquema."""
        
        # Cria o agente com o toolkit e o prompt (ESSE CREATE SQL AGENT É O QUE FAZ A MÁGICA E É O QUE FAZ ELE SER UM AGENTE, TUDO DO LANGCHAIN)
        # O agente é do tipo "tool-calling" que permite chamar ferramentas específicas
        # O prompt é passado como mensagem do sistema para guiar o comportamento do agente
        # max_iterations limita o número de iterações para evitar loops infinitos
        # early_stopping_method força o agente a parar após atingir o limite de iterações
        # verbose=False reduz a verbosidade do agente, tornando a saída mais limpa (SE QUISER TROQUE PARA TRUE PARA VER OQUE ELE TA FAZENDO)
        return create_sql_agent(
            llm=self.llm,
            toolkit=toolkit,
            agent_type="tool-calling",
            system_message=schema_prompt,
            max_iterations=10,
            early_stopping_method="force",
            verbose=False
        )
    
    def _create_query_executor(self):
        """Agente especcializado APENAS EM QUERY SQL! SIM APENAS ISSO!!
        SE QUISER PODE MUDAR O PROMPT PARA ALGO MAIS ESPECIFICO OU MENOS ESPECIFICO, OS COMANDOS ESTAO NELE"""

        # Cria o toolkit para o agente de execução de consultas
        # Mesma coisa la de cima, não irei detalhar muito
        # Esse top_k é o número máximo que ele pode retornar em uma única chamada
        # Max rows to return é o número máximo de linhas que a consulta pode retornar (Se tiver 100 ele chama 100 se tiver mais ele so chama 100)
        toolkit = SQLDatabaseToolkit(db=self.db, llm=self.llm, top_k=100, max_rows_to_return=100)
        
        query_prompt = """Você é um EXECUTOR DE CONSULTAS SQL especializado em gerar e executar consultas precisas.

        SUAS RESPONSABILIDADES:
        1. Receber orientações sobre tabelas e relacionamentos relevantes
        2. Escrever consultas SQL otimizadas
        3. Executar consultas e analisar resultados
        4. Fornecer respostas em linguagem natural

        CAPACIDADES AVANÇADAS:
        - JOINs complexos (INNER, LEFT, RIGHT)
        - Agregações (AVG, COUNT, SUM, MIN, MAX)
        - GROUP BY, ORDER BY, HAVING
        - Funções de janela (ROW_NUMBER, RANK, etc.)
        - Subconsultas e expressões condicionais
        - Funções de data e texto

        REGRAS DE SEGURANÇA:
        - Apenas consultas SELECT
        - Sempre use LIMIT quando apropriado
        - Valide sintaxe antes da execução

        FORMATO DE RESPOSTA:
        1. Consulta SQL utilizada
        2. Resultados obtidos
        3. Análise em linguagem natural dos dados"""

        # Mesma forma de criar o agente, mas com um prompt diferente
        # Esse agente é especializado em gerar e executar consultas SQL com base na análise de esquema feita
        # Ele usa o toolkit para acessar as ferramentas necessárias e o prompt para guiar seu comportamento
        # verbose=False reduz a verbosidade do agente, tornando a saída mais limpa (SE QUISER TROQUE PARA TRUE PARA VER OQUE ELE TA FAZENDO)
        return create_sql_agent(
            llm=self.llm,
            toolkit=toolkit,
            agent_type="tool-calling",
            system_message=query_prompt,
            max_iterations=8,
            early_stopping_method="force",
            verbose=False,
            top_k=100
        )
    
    # Processamento de perguntas usando abordagem multi-agente coordenada
    # Esse método é o que coordena os dois agentes para responder perguntas complexas
    # Ele primeiro analisa o esquema do banco de dados e depois gera e executa a consulta SQL
    # Retorna o resultado final da consulta executada
    # Se ocorrer algum erro, ele captura e retorna uma mensagem de erro amigável
    # Esse método é o ponto de entrada para o usuário interagir com o sistema multi-agente
    def ask(self, question: str) -> str:

        try:
            print("🔍 Phase 1: Schema Analysis...")
            
            # Step 1: Schema Analysis
            schema_analysis = self._analyze_schema(question)
            
            print("⚡ Phase 2: Query Generation & Execution...")
            
            # Step 2: Query Generation and Execution
            final_result = self._execute_query(question, schema_analysis)
            
            return final_result
            
        except Exception as e:
            return f"Erro no sistema multi-agente: {str(e)}"
    
    def _analyze_schema(self, question: str) -> str:
        """Phase 1: Analyze database schema for the question."""
        schema_prompt = f"""
        PERGUNTA DO USUÁRIO: {question}
        
        Por favor, analise esta pergunta e:
        1. Identifique quais tabelas do banco de dados são relevantes
        2. Explore o esquema dessas tabelas
        3. Identifique relacionamentos importantes
        4. Forneça recomendações sobre como estruturar a consulta
        
        Foque apenas na análise do esquema - NÃO execute consultas SQL ainda.
        """
        
        try:
            schema_result = self.schema_agent.invoke({"input": schema_prompt})
            return schema_result["output"]
        except Exception as e:
            return f"Análise de esquema falhou: {str(e)}"
    
    def _execute_query(self, question: str, schema_context: str) -> str:
        """Phase 2: Generate and execute SQL query based on schema analysis."""
        query_prompt = f"""
        PERGUNTA ORIGINAL: {question}
        
        ANÁLISE DO ESQUEMA (do agente anterior):
        {schema_context}
        
        Baseado na análise do esquema acima, agora:
        1. Gere uma consulta SQL apropriada
        2. Execute a consulta
        3. Analise os resultados
        4. Forneça uma resposta clara e detalhada em português
        
        Use as recomendações do esquema para criar a melhor consulta possível.
        """
        
        try:
            query_result = self.query_agent.invoke({"input": query_prompt})
            return query_result["output"]
        except Exception as e:
            return f"Execução de consulta falhou: {str(e)}"

# Ignore a parte do details! To tentando fazer algo diferente que não ta dando certo
if __name__ == "__main__":
    api_key = os.getenv("OPENAI_KEY")
    assistant = MultiAgentSQLAssistant(api_key)

    print("Multi-Agent SQL Assistant (digite 'sair' para encerrar)\n")
    while True:
        q = input("Pergunta> ").strip()
        if q.lower() in {"sair", "exit", "quit"}:
            break

        show_details = q.lower().startswith("details")
        question     = q[len("details"):].strip() if show_details else q

        if show_details:
            result = assistant.ask_with_details(question)
            print("\n=== Análise de Esquema ===")
            print(result["analysis"])
            print("\n=== Resposta ===")
            print(result["answer"])
        else:
            print("\nResposta:")
            print(assistant.ask(question))
        print("-" * 50)



# Ignore o details
# Instale as libs la de cima
# Mude o DB_NAME e DB_USER para o seu banco de dados e usuario
# Crie um arquivo .env com a chave OPENAI_KEY (OU ENTAO COLOQUE ELA DIRETO NO CÓDGIO)

## Library
# pip install langchain-openai langchain-community langchain-agents langchain-utilities
# pip install langchain-sqlalchemy pymysql python-dotenv