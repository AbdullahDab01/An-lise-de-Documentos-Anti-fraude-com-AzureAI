# Analisar Documentos — Azure AI

Protótipo/PoC do bootcamp DIO (Microsoft Certification Challenge AI-102) para análise de cartões e documentos usando Azure Document Intelligence (Form Recognizer). A aplicação Flask permite enviar imagens ou PDFs, armazena no Azure Blob Storage e extrai campos como nome do portador, número do cartão, validade e banco emissor.

## Pré-requisitos
- Python 3.8+
- Conta no Azure com recursos: Blob Storage e Document Intelligence (Form Recognizer)
- Chave e endpoint do Form Recognizer
- Connection string do Storage e contêiner criado (ou permissões para criá-lo)

## Configuração do .env
Copie o template e preencha suas credenciais:
```bash
cp .env.example .env
```
Campos necessários:
- `STORAGE_CONNECTION_STRING`: connection string completa do Azure Storage
- `CONTAINER_NAME`: nome do contêiner para uploads (ex.: `cartoes`)
- `DOC_ENDPOINT`: endpoint do recurso de Document Intelligence (ex.: `https://<nome>.cognitiveservices.azure.com/`)
- `DOC_KEY`: chave de acesso do Document Intelligence

## Instalação e execução
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
python main.py  # modo desenvolvimento (debug=True)
```
Acesse http://127.0.0.1:5000/ para enviar um arquivo e ver o resultado extraído.

## Estrutura do projeto
- `main.py`: inicializa o Flask e registra rotas.
- `routes/api.py`: rotas de upload e análise, UI minimalista (preto/branco/roxo).
- `services/blob_service.py`: upload de arquivos para Azure Blob Storage.
- `services/document_service.py`: chamada ao Azure Document Intelligence e extração de campos.
- `.env.example`: variáveis necessárias.
- `requirements.txt`: dependências da aplicação.

## Status
Protótipo/PoC focado em demonstrar o fluxo: upload → armazenamento → análise.

## Observações
- Este projeto usa **apenas Azure Document Intelligence**, não utiliza Azure OpenAI.
- Para produção, utilize credenciais seguras (Key Vault) e SAS para acesso controlado aos blobs.
- A heurística de extração pode ser ajustada conforme o modelo ou layout dos cartões analisados.
