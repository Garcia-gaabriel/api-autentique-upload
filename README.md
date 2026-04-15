# 📄 Sistema de Envio de Contratos - Autentique API

Sistema automatizado para envio em lote de contratos para assinatura digital via [API da Autentique](https://docs.autentique.com.br/).

O programa lê um arquivo CSV com os dados dos alunos e signatários, localiza os PDFs correspondentes e envia cada documento para a plataforma Autentique com ordem de assinatura configurável.

---

## ✨ Funcionalidades

- **Envio em lote** de documentos para assinatura digital
- **Múltiplos signatários** por documento (até 6), com ordem de assinatura
- **Leitura dinâmica de CSV** — detecta automaticamente o número de signatários por linha
- **Teste de conexão** com a API antes do envio
- **Logs detalhados** em CSV e TXT com estatísticas de execução
- **Busca automática de PDFs** na pasta `contratos/`

---

## 📁 Estrutura do Projeto

```
api_autentique/
├── main.py                  # Ponto de entrada do sistema
├── config.py                # Configurações e variáveis de ambiente
├── requirements.txt         # Dependências Python
├── .env.example             # Modelo de configuração de ambiente
├── .gitignore               # Arquivos ignorados pelo Git
├── alunos.csv               # (não incluído) Dados dos alunos e signatários
│
├── api/
│   └── autentique_client.py # Cliente da API Autentique (GraphQL)
│
├── csv_data/
│   ├── __init__.py
│   └── csv_processor.py     # Processamento do CSV de entrada
│
├── utils/
│   ├── file_utils.py        # Utilitários de manipulação de arquivos
│   └── logger.py            # Sistema de logging e relatórios
│
├── contratos/               # (não incluído) PDFs dos contratos
└── logs/                    # (não incluído) Logs gerados pela execução
```

---

## 🚀 Como Usar

### 1. Clone ou baixe o repositório

```bash
git clone https://github.com/seu-usuario/api_autentique.git
cd api_autentique
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a API Key

Copie o arquivo de exemplo e insira sua chave da API Autentique:

```bash
cp .env.example .env
```

Edite o arquivo `.env`:

```env
AUTENTIQUE_API_KEY=sua_chave_api_aqui
```

> 💡 Sua API Key pode ser obtida no painel da [Autentique](https://app.autentique.com.br/).

### 5. Prepare o arquivo CSV

Crie um arquivo `alunos.csv` na raiz do projeto com o seguinte formato (separador `;`):

```csv
nome_documento;signatario1_email;signatario1_nome;signatario2_email;signatario2_nome;...;arquivo_pdf
```

**Exemplo:**

```csv
nome_documento;signatario1_email;signatario1_nome;signatario2_email;signatario2_nome;arquivo_pdf
TCE João Silva;joao@email.com;João Silva;professor@univ.com;Prof. Carlos;contrato_joao.pdf
```

- A **primeira coluna** é o nome base do documento
- As colunas seguintes são **pares de email/nome** para cada signatário
- A **última coluna** é o nome do arquivo PDF

### 6. Coloque os PDFs na pasta `contratos/`

```
contratos/
├── contrato_joao.pdf
├── contrato_maria.pdf
└── ...
```

### 7. Execute o programa

```bash
python main.py
```

O sistema irá:
1. Validar as configurações
2. Testar a conexão com a API
3. Carregar e mostrar um resumo dos documentos
4. Aguardar confirmação para iniciar
5. Enviar cada documento com delay configurável entre envios
6. Gerar relatório final com estatísticas na pasta `logs/`

---

## ⚙️ Configurações

As configurações podem ser ajustadas em `config.py` ou via variáveis de ambiente no `.env`:

| Variável | Descrição | Padrão |
|---|---|---|
| `AUTENTIQUE_API_KEY` | Chave de API da Autentique | *(obrigatório)* |
| `PREFIXO_DOCUMENTO` | Prefixo adicionado ao nome dos documentos | `TCE Estagio Obrigatorio` |
| `DELAY_ENTRE_ENVIOS` | Intervalo em segundos entre envios | `2` |
| `TIMEOUT_API` | Timeout das requisições em segundos | `60` |

---

## 📊 Logs e Relatórios

Após cada execução, são gerados na pasta `logs/`:

- **`log_contratos_YYYYMMDD_HHMMSS.csv`** — Log detalhado com timestamp, status, ID do documento e mensagens
- **`resumo_YYYYMMDD_HHMMSS.txt`** — Resumo formatado com estatísticas (total processado, sucessos, erros, signatários)

---

## 🛠️ Tecnologias

- **Python 3.8+**
- **[Requests](https://docs.python-requests.org/)** — Requisições HTTP
- **[python-dotenv](https://github.com/theskumar/python-dotenv)** — Gerenciamento de variáveis de ambiente
- **API Autentique** — GraphQL (upload multipart)

---

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Conta na [Autentique](https://www.autentique.com.br/) com API Key ativa
- Arquivos PDF dos contratos a serem enviados

---

## ⚠️ Observações

- **Não compartilhe sua API Key.** Ela é carregada via `.env` que está no `.gitignore`.
- O sistema utiliza **ordem de assinatura** (`sortable`), ou seja, os signatários recebem o documento na sequência definida no CSV.
- O delay entre envios evita limitação de taxa (rate limiting) da API.

---

## 📝 Licença

Este projeto é de uso pessoal/educacional.
