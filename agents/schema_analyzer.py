from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents import create_sql_agent
from langchain_community.utilities import SQLDatabase
from config.settings import ( 
    OPENAI_API_KEY,
)

class SchemaAnalyzer:
    """Agente especializado apenas na BAGAÇA de analisar schema de DB."""
    
    def __init__(self, database: SQLDatabase):
        # Chamada de modelo (Nad demais)
        self.llm = ChatOpenAI(
            model="gpt-4.1-mini-2025-04-14",
            temperature=0,
            api_key=OPENAI_API_KEY
        )
        
        self.db = database
        self.agent = self._create_schema_analyzer()
    
    def _create_schema_analyzer(self):
        """Cria o agente especializado em análise de schema."""
        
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
    
    def analyze(self, question: str) -> str:
        """
        Analisa o schema do banco para a pergunta fornecida.
        
        Args:
            question: Pergunta do usuário para análise
            
        Returns:
            Análise detalhada do schema relevante
        """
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
            schema_result = self.agent.invoke({"input": schema_prompt})
            return schema_result["output"]
        except Exception as e:
            return f"Análise de esquema falhou: {str(e)}"
