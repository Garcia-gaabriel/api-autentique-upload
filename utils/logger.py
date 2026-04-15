"""
logger.py - Sistema de logging do aplicativo
"""
import csv
import os
from datetime import datetime
from config import PASTA_LOGS

class Logger:
    def __init__(self):
        self.resultados = []
    
    def adicionar_resultado(self, aluno, sucesso, documento_id=None, mensagem="", signatarios=0):
        """Adiciona um resultado ao logger"""
        resultado = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "aluno": aluno,
            "status": "SUCESSO" if sucesso else "ERRO",
            "documento_id": documento_id or "",
            "signatarios": signatarios,
            "mensagem": mensagem
        }
        
        self.resultados.append(resultado)
        return resultado
    
    def salvar_log_csv(self, nome_arquivo=None):
        """Salva todos os resultados em um arquivo CSV"""
        if not self.resultados:
            return None
        
        if not nome_arquivo:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nome_arquivo = f"log_contratos_{timestamp}.csv"
        
        caminho_log = os.path.join(PASTA_LOGS, nome_arquivo)
        
        with open(caminho_log, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=[
                "timestamp", "aluno", "status", "documento_id", 
                "signatarios", "mensagem"
            ], delimiter=';')
            
            writer.writeheader()
            for resultado in self.resultados:
                writer.writerow(resultado)
        
        return caminho_log
    
    def salvar_resumo_txt(self, nome_arquivo=None):
        """Salva um resumo formatado em arquivo de texto"""
        if not self.resultados:
            return None
        
        if not nome_arquivo:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nome_arquivo = f"resumo_{timestamp}.txt"
        
        caminho_resumo = os.path.join(PASTA_LOGS, nome_arquivo)
        
        # Calcula estatísticas
        total = len(self.resultados)
        sucessos = sum(1 for r in self.resultados if r["status"] == "SUCESSO")
        erros = total - sucessos
        total_signatarios = sum(r["signatarios"] for r in self.resultados)
        
        with open(caminho_resumo, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("RESUMO DA EXECUÇÃO - SISTEMA DE CONTRATOS\n")
            f.write("=" * 60 + "\n\n")
            
            f.write(f"Data e hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")
            
            f.write(f"📊 ESTATÍSTICAS:\n")
            f.write(f"  • Total processado: {total}\n")
            f.write(f"  • ✅ Sucessos: {sucessos}\n")
            f.write(f"  • ❌ Erros: {erros}\n")
            f.write(f"  • 👥 Total de signatários: {total_signatarios}\n")
            
            if sucessos > 0:
                f.write(f"\n🎯 DOCUMENTOS CRIADOS:\n")
                for r in self.resultados:
                    if r["status"] == "SUCESSO":
                        f.write(f"  • {r['aluno']} (ID: {r['documento_id']})\n")
                        f.write(f"    Signatários: {r['signatarios']}\n")
            
            f.write("\n" + "=" * 60 + "\n")
        
        return caminho_resumo
    
    def get_estatisticas(self):
        """Retorna estatísticas dos resultados"""
        total = len(self.resultados)
        sucessos = sum(1 for r in self.resultados if r["status"] == "SUCESSO")
        erros = total - sucessos
        total_signatarios = sum(r["signatarios"] for r in self.resultados)
        
        return {
            "total": total,
            "sucessos": sucessos,
            "erros": erros,
            "total_signatarios": total_signatarios,
            "taxa_sucesso": (sucessos / total * 100) if total > 0 else 0
        }