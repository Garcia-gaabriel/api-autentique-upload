"""
file_utils.py - Utilitários para manipulação de arquivos
"""
import os

def criar_pasta_se_nao_existir(nome_pasta):
    """Cria uma pasta se ela não existir"""
    if not os.path.exists(nome_pasta):
        os.makedirs(nome_pasta)
        return True
    return False

def verificar_arquivo_existe(caminho_arquivo):
    """Verifica se um arquivo existe"""
    return os.path.exists(caminho_arquivo)

def obter_nome_arquivo(caminho_completo):
    """Extrai apenas o nome do arquivo de um caminho completo"""
    return os.path.basename(caminho_completo)

def encontrar_arquivo_pdf(caminho_pdf):
    """
    Tenta encontrar um arquivo PDF, procurando em locais comuns
    Retorna o caminho encontrado ou None
    """
    # Se o caminho já existe, retorna
    if os.path.exists(caminho_pdf):
        return caminho_pdf
    
    # Tenta na pasta contratos
    from config import PASTA_CONTRATOS
    nome_arquivo = obter_nome_arquivo(caminho_pdf)
    caminho_tentativa = os.path.join(PASTA_CONTRATOS, nome_arquivo)
    
    if os.path.exists(caminho_tentativa):
        return caminho_tentativa
    
    # Tenta com nome baseado no aluno
    if "contrato_" not in nome_arquivo.lower():
        caminho_tentativa2 = os.path.join(PASTA_CONTRATOS, f"contrato_{nome_arquivo}")
        if os.path.exists(caminho_tentativa2):
            return caminho_tentativa2
    
    return None