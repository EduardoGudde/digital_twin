# 🤖 Gêmeo Digital

Um agente de IA que representa meu perfil profissional em uma página de chat. Ele responde perguntas sobre minha formação, experiência e habilidades como se fosse eu, e sabe agir sozinho quando precisa: registra o contato de quem quer falar comigo e avisa quando recebe uma pergunta que não sabe responder — tudo isso me notificando em tempo real pelo Telegram.

Projeto desenvolvido como exercício de um curso de agentes de IA, com melhorias próprias em cima do material original.

## ✨ Funcionalidades

- **Chat interativo** com interface web feita em [Gradio](https://www.gradio.app/), com tema customizado (dark/light) e exemplos de perguntas prontos
- **Personalidade baseada em dados reais**: o agente é alimentado com um resumo de carreira (`summary.txt`) e o conteúdo extraído do meu perfil do LinkedIn (PDF)
- **Tool calling**: o LLM decide sozinho quando chamar funções específicas, sem precisar de regras fixas no código
  - `record_user_details` — registra nome, e-mail e contexto de quem quer entrar em contato
  - `record_unknown_question` — registra qualquer pergunta que o agente não sabe responder, em vez de inventar uma resposta
- **Notificações em tempo real via Telegram Bot API** sempre que uma dessas ações acontece
- **Multi-provedor de LLM**: o código já vem preparado para trocar entre Ollama (local), Gemini e OpenAI apenas comentando/descomentando algumas linhas

## 🛠️ Tecnologias

- Python
- [Gradio](https://www.gradio.app/) — interface de chat
- [OpenAI SDK](https://github.com/openai/openai-python) — usado como client universal (compatível com Ollama, Gemini e OpenAI via `base_url`)
- [Ollama](https://ollama.com/) — execução do modelo `gpt-oss:120b-cloud`
- [pypdf](https://pypi.org/project/pypdf/) — extração de texto do PDF do LinkedIn
- [Telegram Bot API](https://core.telegram.org/bots/api) — notificações em tempo real

## 📸 Demonstração

**Tela inicial com exemplos de perguntas**

![Tela inicial](assets/screenshots/01-tela-inicial.png)

**Abertura de conversa**

![Abertura da conversa](assets/screenshots/02-abertura-conversa.png)

**Pergunta sobre formação, respondida com base no contexto real**

![Pergunta sobre formação](assets/screenshots/03-pergunta-formacao.png)

**Registro de contato — o agente identifica interesse e usa a tool automaticamente**

![Registro de contato](assets/screenshots/04-registro-contato.png)

![Notificação no Telegram — contato](assets/screenshots/05-telegram-contato.png)

**Pergunta fora do escopo — o agente admite que não sabe e registra em vez de inventar**

![Pergunta desconhecida](assets/screenshots/06-pergunta-desconhecida.png)

![Notificação no Telegram — pergunta desconhecida](assets/screenshots/07-telegram-desconhecida.png)

## 🚀 Rodando localmente

### Pré-requisitos

- Python 3.10+
- [Ollama](https://ollama.com/) instalado e rodando localmente (ou uma API key de Gemini/OpenAI, se preferir usar outro provedor)
- Uma conta no Telegram para criar o bot de notificações

### 1. Clone o repositório

```bash
git clone https://github.com/EduardoGudde/digital_twin.git
cd digital_twin
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure seus dados pessoais

Como o PDF do LinkedIn e o resumo de carreira contêm dados pessoais, eles não estão versionados neste repositório (veja `.gitignore`). Para rodar o projeto você precisa criar, na raiz:

- `linkedin.pdf` — exportação do seu perfil do LinkedIn em PDF
- `summary.txt` — um resumo em texto livre sobre sua carreira, formação e objetivos

### 5. Crie o bot do Telegram

1. Fale com o [@BotFather](https://t.me/BotFather) no Telegram e use `/newbot` para criar seu bot
2. Guarde o token gerado
3. Envie qualquer mensagem para o seu bot recém-criado (ele precisa que você inicie a conversa)
4. Acesse `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates` no navegador e copie o `chat.id` retornado

### 6. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui

# Necessário apenas se for usar Gemini em vez de Ollama
GOOGLE_API_KEY=sua_chave_aqui
```

### 7. Rode o projeto

Com o Ollama rodando em segundo plano:

```bash
python app.py
```

A interface abre automaticamente em `http://localhost:7860`.

## 🔄 Trocando o provedor de LLM

Por padrão o projeto usa Ollama local (`gpt-oss:120b-cloud`). Para usar outro provedor, edite `app.py`: descomente o client correspondente (`gemini` ou `openai`) e a variável `MODEL_NAME`, e aponte `LLM` para o client desejado.

## 📁 Estrutura do projeto

```
digital_twin/
├── app.py           # ponto de entrada, configuração do LLM e loop de chat
├── context.py        # monta o system prompt com base no PDF e no summary.txt
├── tools.py           # definição das tools e integração com o Telegram
├── styles.py          # CSS, JS e exemplos de perguntas da interface
├── requirements.txt
└── .gitignore
```

## 🔮 Próximos passos

- Implementar RAG para buscar apenas os trechos relevantes do contexto em vez de carregar o documento inteiro em cada mensagem
- Adicionar retry automático nas chamadas ao LLM para lidar com picos de indisponibilidade
- Testar outros modelos locais via Ollama para comparar qualidade de resposta e uso de tool calling

## 📚 Créditos

Projeto baseado em um exercício de curso sobre agentes de IA, com adaptações e funcionalidades adicionais implementadas por mim.
