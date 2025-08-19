from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents import create_sql_agent
from langchain_community.utilities import SQLDatabase
from config.settings import (
    OPENAI_API_KEY,
)

class QueryExecutor:
    """Agente especializado APENAS EM QUERY SQL! SIM APENAS ISSO!! UAU!"""
    
    def __init__(self, database: SQLDatabase):
        # Chamada de modelo (Nad demais)
        self.llm = ChatOpenAI(
            model="gpt-4.1-mini-2025-04-14",
            temperature=0,
            api_key=OPENAI_API_KEY
        )
        
        self.db = database
        self.agent = self._create_query_executor()
    
    def _create_query_executor(self):
        """
        Agente especializado APENAS EM QUERY SQL! SIM APENAS ISSO!!
        SE QUISER PODE MUDAR O PROMPT PARA ALGO MAIS ESPECIFICO OU MENOS ESPECIFICO, OS COMANDOS ESTAO NELE
        """

        # Cria o toolkit para o agente de execução de consultas
        # Mesma coisa la de cima, não irei detalhar muito
        # Esse top_k é o número máximo que ele pode retornar em uma única chamada
        # Max rows to return é o número máximo de linhas que a consulta pode retornar (Se tiver 100 ele chama 100 se tiver mais ele so chama 100)
        toolkit = SQLDatabaseToolkit(
            db=self.db, 
            llm=self.llm, 
            top_k=100, 
            max_rows_to_return=100
        )
        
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
    
    def execute_query(self, question: str, schema_context: str) -> str:
        """
        Gera e executa uma consulta SQL baseada na pergunta e contexto do schema.
        
        Args:
            question: Pergunta original do usuário
            schema_context: Análise do schema feita pelo SchemaAnalyzer
            
        Returns:
            Resultado da execução da query com análise em linguagem natural
        """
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
            query_result = self.agent.invoke({"input": query_prompt})
            return query_result["output"]
        except Exception as e:
            return f"Execução de consulta falhou: {str(e)}"
