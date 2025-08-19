import os
from typing import List, Dict

# PEDI PRO GPT CRIAR ESTA BAGACA AQUI
# SO PARA FICAR MAIS BONITIN, SEI PORRA DE NADA QUE ELE FEZ AQUI!

def validate_environment() -> Dict[str, bool]:
    validation = {
        "openai_key": bool(os.getenv("OPENAI_KEY")),
        "env_file": os.path.exists(".env")
    }
    
    return validation

def print_validation_status():
    """Imprime o status da validação do ambiente."""
    status = validate_environment()
    
    print("🔍 Validação do Ambiente:")
    print("=" * 40)
    
    for key, value in status.items():
        status_icon = "✅" if value else "❌"
        readable_key = key.replace("_", " ").title()
        print(f"{status_icon} {readable_key}: {'OK' if value else 'FALTANDO'}")
    
    if not all(status.values()):
        print("\n⚠️  Alguns itens precisam de atenção!")
        if not status["env_file"]:
            print("   - Crie um arquivo .env na raiz do projeto")
        if not status["openai_key"]:
            print("   - Adicione OPENAI_KEY no arquivo .env")

def get_available_databases() -> Dict[str, List[str]]:
    """
    Retorna lista de bancos disponíveis organizados por tipo.
    
    Returns:
        Dict com bancos locais e CTU disponíveis
    """
    return {
        "local": [
            "employees",      # https://dev.mysql.com/doc/employee/en/sakila-structure.html
            "netflixdb",      # https://github.com/lerocha/netflixdb
            "Chinook"         # https://github.com/lerocha/chinook-database
        ],
        "ctu": [
            "SalesDB",        # Banco padrão CTU
            # Adicione outros bancos CTU conforme necessário
        ]
    }

def print_available_databases():
    """Imprime os bancos disponíveis de forma organizada."""
    databases = get_available_databases()
    
    print("📊 Bancos de Dados Disponíveis:")
    print("=" * 40)
    
    print("\n🏠 Locais (necessário instalação):")
    for db in databases["local"]:
        print(f"   - {db}")
    
    print("\n🌐 CTU Online (prontos para uso):")
    for db in databases["ctu"]:
        print(f"   - {db}")
    
    print("\n💡 Configurado para usar banco padrão automaticamente")

def format_query_result(result: str, max_length: int = 1000) -> str:
    """
    Formata resultado de query para exibição mais limpa.
    
    Args:
        result: Resultado da query
        max_length: Tamanho máximo do texto
        
    Returns:
        Resultado formatado
    """
    if len(result) <= max_length:
        return result
    
    return result[:max_length] + "\n\n... (resultado truncado) ..."
