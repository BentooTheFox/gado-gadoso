# Gado Gadoso 💘🤖

> *Bot simples que envia mensagens para você não se sentir sozinho!*


![Python](https://img.shields.io/badge/Python_3.7+-yellow)
![MIT](https://img.shields.io/badge/license-MIT-darkgreen)
![Sem IA](https://img.shields.io/badge/Sem_IA-F97316)

Um bot automatizado em Python desenvolvido para enviar mensagens leves e motivacionais de "Bom dia" e "Boa noite" diretamente via Telegram. O sistema realiza *web scraping* no portal **Pensador**, armazena as frases localmente em cache para otimizar requisições e escolhe a mensagem ideal com base no horário de execução.

---

## ✨ Funcionalidades

- **Web Scraping Automatizado:** Coleta frases de categorias específicas (manhã e noite) utilizando `BeautifulSoup4`.
- **Cache Local:** Salva as frases coletadas em `usr/love_addon_phrases.json`, evitando raspagens desnecessárias a cada execução.
- **Seleção Inteligente por Horário:**
  - **Entre 01h e 13h:** Seleciona uma frase da categoria *Dia* (`day`).
  - **Demais horários:** Seleciona uma frase da categoria *Noite* (`night`).
- **Integração com Telegram:** Envia a mensagem escolhida diretamente para um chat específico usando a API oficial de Bots do Telegram.
- **Sistema de Logs e Segurança:** Decorador customizado (`@run_function`) que registra execuções e captura/loga exceções detalhadas no arquivo `LOG.log`.
- **Pronto para Automação:** Projetado para ser executado de forma agendada via **Cron Job** (ou ferramentas similares como GitHub Actions, Task Scheduler, etc.).

---

## 🗂️ Estrutura do Projeto

```text
.
├── main.py                  # Ponto de entrada: inicializa o bot e dispara a mensagem via API do Telegram
├── LOG.log                  # Arquivo de logs gerado automaticamente em tempo de execução
├── usr/
│   └── love_addon_phrases.json # Cache local das frases baixadas (gerado automaticamente)
└── src/
    ├── safety.py            # Configuração de logging e decorador de tratamento de erros
    └── scrapper.py          # Lógica de scraping, gerenciamento de cache e escolha de frases
```

---

## 🚀 Pré-requisitos

- **Python:** Versão `3.7+`
  - `Requests`
  - `BeautifulSoup`

- **Telegram**: `CHAT_ID` de destino.

---

## 🔧 Instalação e Configuração

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/BentooTheFox/gado-gadoso
   cd https://github.com/BentooTheFox/gado-gadoso
   ```

2. **Instale as dependências:**
   ```bash
   pip install requests beautifulsoup4
   ```

3. **Configure as Variáveis de Ambiente:**
   O script exige uma variável de ambiente configurada no sistema onde será executado:
   - `CHAT_ID`: O identificador numérico do chat/usuário que receberá as mensagens.

   **Exemplo no Linux/macOS:**
   ```bash
   export CHAT_ID="seu_chat_id_aqui"
   ```
   Para Windows, basta adicionar uma variável de ambiente chamada "CHAT_ID" contendo o seu chat id.

---

## 💻 Como Usar

### Execução Manual
Para testar o envio imediato de uma mensagem (na primeira execução, o script fará o download das frases e criará o arquivo JSON):

```bash
python main.py
```

### Automação (Cron Job) (recomendado para melhor experiência)
Como o `main.py` foi desenhado para disparos pontuais, você pode configurá-lo no `crontab` (Linux) ou `taskschd.msc` (Windows) para rodar automaticamente nos horários desejados:

```bash
# Abre o editor do crontab
crontab -e

# Exemplo: Enviar mensagem todos os dias às 08:00 e às 22:00
0 8,22 * * * export BOT_TOKEN="seu_token" && export CHAT_ID="seu_id" && /caminho/para/venv/bin/python /caminho/para/main.py
```
---

## 📝 Logs e Monitoramento

Todas as operações de leitura de cache, requisições de scraping e eventuais falhas são registradas no arquivo `LOG.log` na raiz do projeto, seguindo o formato:

```text
INFO - scrapper.choose_phrase
    Mensagem: [choose_phrase] OK!
    Arquivo: src.safety
    Linha: 30
```

---

## 📄 Licença

Este projeto está sob a licença `MIT`. Consulte o arquivo `LICENSE` para mais detalhes.

---

🦊 ~ Feito com ❤️ por **Bentoo The Fox** 
