"""
autentique_client.py - Cliente da API Autentique
"""
import requests
import json
from config import API_URL, API_KEY, TIMEOUT_API

class AutentiqueClient:
    def __init__(self):
        self.api_url = API_URL
        self.api_key = API_KEY
        self.headers = {'Authorization': f'Bearer {self.api_key}'}
    
    def criar_documento(self, nome_documento, signatarios, caminho_pdf):
        """
        Cria um documento no Autentique com múltiplos signatários
        
        Args:
            nome_documento: Nome do documento
            signatarios: Lista de dicionários com email, nome, ordem
            caminho_pdf: Caminho do arquivo PDF
        
        Returns:
            dict: Resultado da operação
        """
        # Prepara signatários para API
        signatarios_api = []
        for sig in signatarios:
            signatario = {
                "email": sig["email"],
                "action": sig.get("acao", "SIGN")
            }
            if sig.get("nome"):
                signatario["name"] = sig["nome"]
            signatarios_api.append(signatario)
        
        # Query GraphQL
        operations = {
            "query": """
            mutation CreateDocumentMutation($document: DocumentInput!, $signers: [SignerInput!]!, $file: Upload!) {
              createDocument(document: $document, signers: $signers, file: $file) {
                id
                name
                sortable
                created_at
              }
            }
            """,
            "variables": {
                "document": {
                    "name": nome_documento,
                    "sortable": True,  # Ativa ordem de assinatura
                    "message": "Por favor, assine na ordem solicitada."
                },
                "signers": signatarios_api,
                "file": None
            }
        }
        
        # Mapeamento do arquivo
        map_data = {"file": ["variables.file"]}
        
        try:
            from utils.file_utils import obter_nome_arquivo
            nome_arquivo = obter_nome_arquivo(caminho_pdf)
            
            # Prepara arquivos para upload
            files = [
                ('operations', (None, json.dumps(operations), 'application/json')),
                ('map', (None, json.dumps(map_data), 'application/json')),
                ('file', (nome_arquivo, open(caminho_pdf, 'rb'), 'application/pdf'))
            ]
            
            # Faz requisição
            response = requests.post(
                self.api_url, 
                headers=self.headers, 
                files=files, 
                timeout=TIMEOUT_API
            )
            
            # Fecha o arquivo
            files[2][1][1].close()
            
            # Processa resposta
            if response.status_code != 200:
                return {
                    "sucesso": False,
                    "mensagem": f"API retornou status {response.status_code}",
                    "detalhes": response.text[:200]
                }
            
            resultado = response.json()
            
            if "errors" in resultado:
                return {
                    "sucesso": False,
                    "mensagem": f"Erro GraphQL",
                    "detalhes": resultado['errors']
                }
            
            # Sucesso!
            documento = resultado["data"]["createDocument"]
            return {
                "sucesso": True,
                "documento": documento,
                "documento_id": documento["id"],
                "mensagem": f"Documento criado com ID: {documento['id']}"
            }
            
        except requests.exceptions.Timeout:
            return {
                "sucesso": False,
                "mensagem": "Timeout na conexão com a API"
            }
        except Exception as e:
            return {
                "sucesso": False,
                "mensagem": f"Erro inesperado: {str(e)}"
            }
    
    def testar_conexao(self):
        """Testa a conexão com a API"""
        query = {"query": "{ me { id name email } }"}
        
        try:
            response = requests.post(
                self.api_url, 
                headers=self.headers, 
                json=query, 
                timeout=10
            )
            
            if response.status_code == 200:
                resultado = response.json()
                if "errors" not in resultado:
                    return {
                        "sucesso": True,
                        "mensagem": "✅ Conexão com API estabelecida"
                    }
            
            return {
                "sucesso": False,
                "mensagem": f"❌ Falha na conexão. Status: {response.status_code}"
            }
            
        except Exception as e:
            return {
                "sucesso": False,
                "mensagem": f"❌ Erro de conexão: {str(e)}"
            }