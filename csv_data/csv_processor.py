"""
csv_processor.py - Processamento de arquivos CSV
"""
import os
from config import ARQUIVO_CSV, PREFIXO_DOCUMENTO

class CSVProcessor:
    def __init__(self):
        self.documentos = []
    
    def ler_csv(self):
        """
        Lê o arquivo CSV e extrai os dados.
        Formato: nome_aluno;email1;nome1;email2;nome2;...;arquivo_pdf
        """
        if not os.path.exists(ARQUIVO_CSV):
            print(f"❌ Arquivo '{ARQUIVO_CSV}' não encontrado!")
            return []
        
        try:
            with open(ARQUIVO_CSV, 'r', encoding='utf-8') as f:
                linhas = f.readlines()
            
            print(f"📊 Linhas no CSV: {len(linhas)}")
            
            for i, linha in enumerate(linhas, 1):
                linha = linha.strip()
                
                # Pula cabeçalho
                if i == 1 and ("nome_" in linha.lower() or "signatario" in linha.lower()):
                    print(f"✅ Cabeçalho detectado e ignorado")
                    continue
                
                if not linha:
                    continue
                
                # Processa linha
                documento = self._processar_linha(linha, i)
                if documento:
                    self.documentos.append(documento)
            
            print(f"✅ {len(self.documentos)} documento(s) carregado(s)")
            return self.documentos
            
        except Exception as e:
            print(f"❌ Erro ao ler CSV: {str(e)}")
            return []
    
    def _processar_linha(self, linha, numero_linha):
        """Processa uma linha individual do CSV"""
        partes = linha.split(";")
        
        if len(partes) < 3:
            print(f"[{numero_linha-1}] ⚠️  Linha mal formatada")
            return None
        
        # Extrai dados básicos
        nome_aluno = partes[0].strip()
        arquivo_pdf = partes[-1].strip()
        
        # Cria nome do documento com prefixo
        nome_documento = f"{PREFIXO_DOCUMENTO} - {nome_aluno}"
        
        # Extrai signatários dinamicamente
        signatarios = self._extrair_signatarios(partes)
        
        if not signatarios:
            print(f"[{numero_linha-1}] ⚠️  {nome_aluno}: Nenhum signatário encontrado")
            return None
        
        return {
            "numero": numero_linha - 1,  # Ajusta para pular cabeçalho
            "nome_aluno": nome_aluno,
            "nome_documento": nome_documento,
            "arquivo_pdf": arquivo_pdf,
            "signatarios": signatarios,
            "total_signatarios": len(signatarios)
        }
    
    def _extrair_signatarios(self, partes):
        """Extrai signatários dinamicamente da linha"""
        signatarios = []
        ordem = 1
        
        # Percorre pares de email/nome (índices 1 a n-1)
        i = 1
        while i < len(partes) - 1:  # -1 para excluir o arquivo PDF
            if i + 1 >= len(partes) - 1:  # Verifica se temos par completo
                break
            
            email = partes[i].strip()
            nome = partes[i + 1].strip()
            
            # Para se encontrar email vazio
            if not email:
                break
            
            # Adiciona signatário
            nome_final = nome if nome else f"Signatário {ordem}"
            signatarios.append({
                "email": email,
                "nome": nome_final,
                "ordem": ordem,
                "acao": "SIGN"
            })
            
            i += 2
            ordem += 1
        
        return signatarios
    
    def mostrar_resumo_carregamento(self):
        """Mostra resumo dos documentos carregados"""
        if not self.documentos:
            print("❌ Nenhum documento carregado")
            return
        
        print("\n📋 RESUMO DOS DOCUMENTOS CARREGADOS:")
        print("=" * 50)
        
        total_signatarios = sum(d['total_signatarios'] for d in self.documentos)
        
        for doc in self.documentos:
            print(f"🎓 {doc['nome_aluno']}:")
            print(f"   • Documento: {doc['nome_documento']}")
            print(f"   • Signatários: {doc['total_signatarios']}")
            print(f"   • Arquivo: {doc['arquivo_pdf']}")
            
            # Mostra signatários
            for sig in doc['signatarios']:
                emoji = "🎓" if doc['nome_aluno'].lower() in sig['nome'].lower() else "👤"
                print(f"     {sig['ordem']}. {emoji} {sig['nome']} <{sig['email']}>")
            
            print()
        
        print(f"📊 TOTAL: {len(self.documentos)} alunos, {total_signatarios} signatários")
        print("=" * 50)