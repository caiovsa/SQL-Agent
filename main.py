import os
import sys

# Adiciona o diretório raiz ao path para permitir imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.sql_assistant import MultiAgentSQLAssistant
from utils.helpers import (
    print_validation_status, 
    print_available_databases, 
    format_query_result
)
from config.settings import OPENAI_API_KEY

def print_welcome_message():
    """Imprime mensagem de boas-vindas com informações úteis."""
    print("=" * 60)
    print("🤖 Multi-Agent SQL Assistant - Versão Organizada!")
    print("=" * 60)
    print("Agora com estrutura de pastas limpa e comentários preservados!")
    print()
    
    # Valida ambiente
    print_validation_status()
    print()
    
    # Mostra bancos disponíveis
    print_available_databases()
    print()



def main():
    """Função principal do sistema."""
    
    # Verifica se a chave da API está configurada
    if not OPENAI_API_KEY:
        print("❌ OPENAI_KEY não encontrada!")
        print("   Configure no arquivo .env ou nas variáveis de ambiente")
        return
    
    # Mostra mensagem de boas-vindas
    print_welcome_message()
    
    try:
        # Inicializa o assistente com banco padrão
        assistant = MultiAgentSQLAssistant()
        print(f"🎯 {assistant.get_database_info()}")
        print()
        
        print("Multi-Agent SQL Assistant (digite 'sair' para encerrar)\n")
        
        while True:
            try:
                user_input = input("Pergunta> ").strip()
                
                if not user_input:
                    continue
                
                # Comandos de controle
                if user_input.lower() in {"sair", "exit", "quit"}:
                    print("👋 Até mais!")
                    break
                elif user_input.lower() == "info":
                    print(f"📊 {assistant.get_database_info()}")
                    continue
                
                # Processamento de perguntas
                question = user_input
                
                print()  # Linha em branco para melhor formatação
                
                # Resposta normal
                print("📊 Resposta:")
                result = assistant.ask(question)
                print(format_query_result(result))
                
                print("-" * 50)
                
            except KeyboardInterrupt:
                print("\n👋 Programa interrompido pelo usuário!")
                break
            except Exception as e:
                print(f"❌ Erro inesperado: {str(e)}")
                continue
                
    except Exception as e:
        print(f"❌ Erro ao inicializar: {str(e)}")
        print("\n💡 Verificações:")
        print("1. Verifique se as dependências estão instaladas")
        print("2. Verifique a configuração do banco de dados")
        print("3. Verifique a chave da API OpenAI")

if __name__ == "__main__":
    main()