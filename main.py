"""
main.py - Arquivo principal do sistema
"""
import time
from config import (
    DELAY_ENTRE_ENVIOS, 
    PASTA_CONTRATOS,
    validar_configuracoes
)
from utils.file_utils import criar_pasta_se_nao_existir, encontrar_arquivo_pdf
from utils.logger import Logger
from csv_data.csv_processor import CSVProcessor
from api.autentique_client import AutentiqueClient

class SistemaContratos:
    def __init__(self):
        self.processor = CSVProcessor()
        self.client = AutentiqueClient()
        self.logger = Logger()
    
    def inicializar(self):
        """Inicializa o sistema"""
        print("SISTEMA DE ENVIO DE CONTRATOS - AUTENTIQUE")
        print("=" * 60)
        
        # Valida configurações
        if not validar_configuracoes():
            return False
        
        # Cria pastas necessárias
        criar_pasta_se_nao_existir(PASTA_CONTRATOS)
        criar_pasta_se_nao_existir("logs")
        
        # Testa conexão com API
        print("\n🔌 Testando conexão com API...")
        resultado_teste = self.client.testar_conexao()
        print(resultado_teste["mensagem"])
        
        if not resultado_teste["sucesso"]:
            return False
        
        return True
    
    def processar_documento(self, documento):
        """Processa um documento individual"""
        print(f"\n[{documento['numero']}] 🎓 ALUNO: {documento['nome_aluno']}")
        print(f"     📄 Documento: {documento['nome_documento']}")
        print(f"     👥 Signatários: {documento['total_signatarios']}")
        print(f"     📁 Arquivo: {documento['arquivo_pdf']}")
        
        # Mostra ordem de assinatura
        print(f"     🔢 Ordem de assinatura:")
        for sig in documento['signatarios']:
            e_aluno = documento['nome_aluno'].lower() in sig['nome'].lower()
            emoji = "🎓" if e_aluno else "👤"
            print(f"        {sig['ordem']}. {emoji} {sig['nome']} <{sig['email']}>")
        
        # Verifica e encontra arquivo
        arquivo_encontrado = encontrar_arquivo_pdf(documento['arquivo_pdf'])
        
        if not arquivo_encontrado:
            print(f"     ❌ Arquivo não encontrado!")
            self.logger.adicionar_resultado(
                documento['nome_aluno'],
                False,
                mensagem=f"Arquivo não encontrado: {documento['arquivo_pdf']}",
                signatarios=documento['total_signatarios']
            )
            return
        
        print(f"     ✅ Arquivo encontrado: {arquivo_encontrado}")
        
        # Envia para Autentique
        print(f"     📤 Enviando para Autentique...")
        resultado = self.client.criar_documento(
            documento['nome_documento'],
            documento['signatarios'],
            arquivo_encontrado
        )
        
        if resultado["sucesso"]:
            print(f"     ✅ {resultado['mensagem']}")
            self.logger.adicionar_resultado(
                documento['nome_aluno'],
                True,
                resultado["documento_id"],
                resultado["mensagem"],
                documento['total_signatarios']
            )
        else:
            print(f"     ❌ {resultado['mensagem']}")
            if "detalhes" in resultado:
                print(f"        Detalhes: {resultado['detalhes']}")
            self.logger.adicionar_resultado(
                documento['nome_aluno'],
                False,
                mensagem=resultado["mensagem"],
                signatarios=documento['total_signatarios']
            )
    
    def executar(self):
        """Executa o sistema completo"""
        if not self.inicializar():
            return
        
        # Carrega documentos do CSV
        print(f"\n📂 Carregando documentos do CSV...")
        documentos = self.processor.ler_csv()
        
        if not documentos:
            print("❌ Nenhum documento para processar")
            return
        
        # Mostra resumo
        self.processor.mostrar_resumo_carregamento()
        
        input("\n⏯️  Pressione Enter para iniciar o envio...")
        
        print(f"\n🚀 INICIANDO ENVIO DE CONTRATOS")
        print("=" * 60)
        
        # Processa cada documento
        for i, documento in enumerate(documentos):
            self.processar_documento(documento)
            
            # Aguarda entre envios (exceto no último)
            if i < len(documentos) - 1:
                print(f"     ⏳ Aguardando {DELAY_ENTRE_ENVIOS} segundos...")
                time.sleep(DELAY_ENTRE_ENVIOS)
        
        # Gera relatório final
        self.gerar_relatorio_final()
    
    def gerar_relatorio_final(self):
        """Gera relatório final da execução"""
        print("\n" + "=" * 60)
        print("📊 GERANDO RELATÓRIO FINAL")
        print("=" * 60)
        
        # Salva logs
        log_csv = self.logger.salvar_log_csv()
        log_resumo = self.logger.salvar_resumo_txt()
        
        # Mostra estatísticas
        stats = self.logger.get_estatisticas()
        
        print(f"\n🎯 ESTATÍSTICAS FINAIS:")
        print(f"   • Processados: {stats['total']}")
        print(f"   • ✅ Sucessos: {stats['sucessos']}")
        print(f"   • ❌ Erros: {stats['erros']}")
        print(f"   • 👥 Total signatários: {stats['total_signatarios']}")
        print(f"   • 📈 Taxa de sucesso: {stats['taxa_sucesso']:.1f}%")
        
        print(f"\n📁 Logs disponíveis na pasta 'logs/':")
        if log_csv:
            print(f"   1. {log_csv.split('/')[-1]} (CSV completo)")
        if log_resumo:
            print(f"   2. {log_resumo.split('/')[-1]} (Resumo formatado)")
        
        print("\n🎉 Processamento finalizado!")

# Ponto de entrada do programa
if __name__ == "__main__":
    sistema = SistemaContratos()
    sistema.executar()