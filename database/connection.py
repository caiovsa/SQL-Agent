from langchain_community.utilities import SQLDatabase
from config.settings import get_default_db_uri, get_local_db_uri, get_ctu_db_uri

class DatabaseManager:
    """
    Gerenciador de conexões com diferentes bancos de dados.
    """
    
    def __init__(self):
        self.db = None
        self._current_uri = None
    
    def connect_default(self) -> SQLDatabase:
        """
        Conecta no banco padrão configurado no settings.py
        """
        uri = get_default_db_uri()
        return self._connect(uri)
    
    def connect_local(self, database_name: str) -> SQLDatabase:
        """
        Conecta em um banco local específico.
        
        Args:
            database_name: Nome do banco local (ex: "employees", "netflixdb", "Chinook")
        """
        uri = get_local_db_uri(database_name)
        return self._connect(uri)
    
    def connect_ctu(self, database_name: str) -> SQLDatabase:
        """
        Conecta em um banco CTU específico.
        
        Args:
            database_name: Nome do banco CTU (ex: "SalesDB")
        """
        uri = get_ctu_db_uri(database_name)
        return self._connect(uri)
    
    def _connect(self, db_uri: str) -> SQLDatabase:
        """
        Cria uma conexão no DB usando LangChain SQLdatabase
        """
        try:
            self.db = SQLDatabase.from_uri(db_uri)
            self._current_uri = db_uri
            print(f"✅ Conectado ao banco: {db_uri.split('/')[-1]}")
            return self.db
        except Exception as e:
            print(f"❌ Erro ao conectar no banco: {str(e)}")
            raise
    
    def get_current_connection(self) -> SQLDatabase:
        """Retorna a conexão atual ou conecta no padrão se não houver."""
        if self.db is None:
            return self.connect_default()
        return self.db
    
    def get_connection_info(self) -> str:
        """Retorna informações sobre a conexão atual."""
        if self._current_uri:
            return f"Conectado em: {self._current_uri.split('/')[-1]}"
        return "Nenhuma conexão ativa"
