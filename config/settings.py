import os
from dotenv import load_dotenv

# .env os tem o sacaninha da chave GPT, pode passar da forma que quiser
load_dotenv()

# DBS LOCAIS
# Esses bancos ficam no localhost, então é so baixar seguindo os LINKS

# https://dev.mysql.com/doc/employee/en/sakila-structure.html
LOCAL_DB_EMPLOYEES = "employees"
# https://github.com/lerocha/netflixdb
LOCAL_DB_NETFLIX = "netflixdb"
# https://github.com/lerocha/chinook-database
LOCAL_DB_CHINOOK = "Chinook"


# CREDENCIAIS DO MEU BANCO SQL LOCAL!
# Mude aqui USANDO SEU USUARIO E SENHA!!!
# user:senha ---> user sql_reader1  //senha Strong*123
# LEMBRE QUE ESTA BOMBA PODE FAZER ALTERACOES NO SEU DB! EU CRIEI UM USUARIO SO PARA ISSO!!!
DB_USER = "sql_reader1:Strong*123"

# BANCOS CTU (ONLINE)
# Esse aqui é o DB que tu pode pegar no site:
# https://relational.fel.cvut.cz/search
# Tu passa o nome do DB aqui e ja era, tem tambem o HOST, USER e SENHA, mas esses são fixos (Padrões)
DB_CTU_SALESDB = "SalesDB"
DB_CTU_HOST = "relational.fel.cvut.cz"
DB_CTU_USER = "guest:ctu-relational"
DB_CTU_PORT = 3306


# Chave da bomba do GPT
OPENAI_API_KEY = os.getenv("OPENAI_KEY")


# URL
def get_local_db_uri(database_name: str) -> str:
    """
    Gera URI de conexão para bancos locais.
    Como para exemplo é melhor usar a conexao com os DBs online da CTU, 
    deixe comentando apenas quando voce baixar algum DB para teste local
    """
    return f"mysql+pymysql://{DB_USER}@localhost:3306/{database_name}"

def get_ctu_db_uri(database_name: str) -> str:
    """
    Gera URI de conexão para bancos CTU online.
    VARIOS DBs disponíveis no CTU (Link la em cima)
    """
    return f"mysql+pymysql://{DB_CTU_USER}@{DB_CTU_HOST}:{DB_CTU_PORT}/{database_name}"


# Escolha qual banco usar por padrão
# TA DEFAULT O CTU, DEPOIS MUDE CASO VOCE QUEIRA TESTAR COM ALGUMA BOMBA LOCAL!
DEFAULT_DATABASE = "ctu"  # "local" ou "ctu"
DEFAULT_DB_NAME = DB_CTU_SALESDB  # ou LOCAL_DB_EMPLOYEES para local

def get_default_db_uri() -> str:
    """Retorna a URI do banco padrão configurado."""
    if DEFAULT_DATABASE == "local":
        return get_local_db_uri(DEFAULT_DB_NAME)
    else:
        return get_ctu_db_uri(DEFAULT_DB_NAME)
