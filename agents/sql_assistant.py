from database.connection import DatabaseManager
from agents.schema_analyzer import SchemaAnalyzer
from agents.query_executor import QueryExecutor

class MultiAgentSQLAssistant:
    """
    Assistente SQL Multi-Agente organizado e estruturado!
    
    Esse método é o que coordena os dois agentes para responder perguntas complexas
    Ele primeiro analiza o esquema do banco de dados e depois gera e executa a consulta SQL
    Retorna o resultado final da consulta executada
    Se ocorrer algum erro, ele captura e retorna uma mensagem de erro amigável
    Esse método é o ponto de entrada para o usuário interagir com o sistema multi-agente
    """

    def __init__(self, database_name: str = None, database_type: str = "default"):
        """
        Inicializa o assistente SQL multi-agente.
        
        Args:
            database_name: Nome específico do banco (opcional)
            database_type: Tipo de banco ("default", "local", "ctu")
        """
        self.db_manager = DatabaseManager()
        
        # Conecta no banco apropriado
        if database_type == "local" and database_name:
            self.database = self.db_manager.connect_local(database_name)
        elif database_type == "ctu" and database_name:
            self.database = self.db_manager.connect_ctu(database_name)
        else:
            self.database = self.db_manager.connect_default()
        
        # Criação dos "agents" com funcoes especificas e especializados
        # Primeiro agente: Análise de esquema
        # Segundo agente: Execução de consultas SQL
        self.schema_agent = SchemaAnalyzer(self.database)
        self.query_agent = QueryExecutor(self.database)
    
    def ask(self, question: str) -> str:
        """
        Processamento de perguntas usando abordagem multi-agente coordenada!
        
        Args:
            question: Pergunta do usuário sobre o banco de dados
            
        Returns:
            Resposta completa baseada na análise multi-agente
        """
        try:
            print("🔍 Phase 1: Schema Analysis...")
            
            # Step 1: Schema Analysis
            schema_analysis = self.schema_agent.analyze(question)
            
            print("⚡ Phase 2: Query Generation & Execution...")
            
            # Step 2: Query Generation and Execution
            final_result = self.query_agent.execute_query(question, schema_analysis)
            
            return final_result
            
        except Exception as e:
            return f"Erro no sistema multi-agente: {str(e)}"
    
    def get_database_info(self) -> str:
        """Retorna informações sobre o banco atual."""
        return self.db_manager.get_connection_info()
