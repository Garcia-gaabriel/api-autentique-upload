"""
config.py - Configurações do sistema
"""
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# ============ CONFIGURAÇÕES DA API ============
API_URL = "https://api.autentique.com.br/v2/graphql"
API_KEY = os.getenv("AUTENTIQUE_API_KEY", "")

# ============ CONFIGURAÇÕES DO SISTEMA ============
PREFIXO_DOCUMENTO = "TCE Estagio Obrigatorio"
DELAY_ENTRE_ENVIOS = 2  # segundos
TIMEOUT_API = 60  # segundos

# ============ CONFIGURAÇÕES DE PASTAS ============
PASTA_CONTRATOS = "contratos"
PASTA_LOGS = "logs"
ARQUIVO_CSV = "alunos.csv"

# ============ VALIDAÇÕES ============
def validar_configuracoes():
    """Valida as configurações do sistema"""
    if not API_KEY or API_KEY == "sua_chave_aqui":
        print("❌ ERRO: Chave API não configurada")
        print("💡 Crie um arquivo .env com AUTENTIQUE_API_KEY=sua_chave")
        return False
    
    if not os.path.exists(ARQUIVO_CSV):
        print(f"❌ ERRO: Arquivo '{ARQUIVO_CSV}' não encontrado")
        return False
    
    return True