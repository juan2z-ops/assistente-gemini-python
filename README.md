# Assistente CLI com Google Gemini em Python

Assistente conversacional em linha de comando desenvolvido em **Python**, integrado à API oficial do **Google Gemini** (`google-genai`) utilizando o modelo `gemini-2.5-flash` com contexto de chat contínuo.

## Destaques técnicos

- Integração direta com a SDK oficial `google-genai` (sessão de chat com histórico mantido durante a execução).
- Boas práticas de segurança: leitura de credencial exclusivamente via variável de ambiente (`GEMINI_API_KEY`), sem exposição de chaves no código.
- Validação de configuração inicial e tratamento de interrupções/erros de chamada à API.

## Tecnologias utilizadas

- **Python 3.10+**
- **Google GenAI SDK (`google-genai`)**

## Como executar

1. Clone o repositório e instale a dependência:
   ```bash
   git clone https://github.com/juan2z-ops/assistente-gemini-python.git
   cd assistente-gemini-python
   pip install -r requirements.txt
   ```
2. Configure a variável de ambiente `GEMINI_API_KEY` (veja `.env.example`):
   - **Windows (PowerShell):**
     ```powershell
     $env:GEMINI_API_KEY="sua_chave_api_aqui"
     ```
   - **Linux / macOS:**
     ```bash
     export GEMINI_API_KEY="sua_chave_api_aqui"
     ```
3. Execute o assistente:
   ```bash
   python assistente.py
   ```
