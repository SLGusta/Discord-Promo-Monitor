# Bot de Promoções da TerabyteShop para Discord

## Descrição

Este projeto consiste em um bot desenvolvido em Python que monitora automaticamente a página de promoções da [TerabyteShop](https://www.terabyteshop.com.br?utm_source=chatgpt.com) e envia notificações em formato embed para um canal do Discord sempre que encontrar produtos com desconto igual ou superior a 50%.

O sistema utiliza:

* `discord.py` para integração com o Discord
* `Selenium` para automação e scraping da página
* `webdriver-manager` para gerenciamento automático do ChromeDriver
* `python-dotenv` para variáveis de ambiente
* `asyncio` para processamento assíncrono

---

# Funcionalidades

* Monitoramento automático a cada 10 minutos
* Filtragem de promoções acima de 50%
* Embed estilizado no Discord
* Exibição de:

  * Nome do produto
  * Preço antigo
  * Novo preço
  * Percentual de desconto
  * Imagem do produto
  * Botão para acessar a oferta
* Sistema de cores baseado no desconto
* Execução headless do navegador

---

# Estrutura do Projeto

```bash
.
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

# Requisitos

* Python 3.10+
* Google Chrome instalado
* Token de bot do Discord
* ID do canal do Discord

---

# Instalação

## 1. Clone o projeto

```bash
git clone https://github.com/seu-usuario/terabyte-discord-bot.git
cd terabyte-discord-bot
```

---

## 2. Crie um ambiente virtual

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

# Dependências

Crie um arquivo `requirements.txt`:

```txt
discord.py
selenium
webdriver-manager
python-dotenv
```

---

# Configuração do `.env`

Crie um arquivo `.env` na raiz do projeto:

```env
BOT_TOKEN=SEU_TOKEN_AQUI
DISCORD_CHANNEL_ID=123456789012345678
```

---

# Como obter o Token do Discord

1. Acesse o portal de desenvolvedores do Discord:

[Discord Developer Portal](https://discord.com/developers/applications?utm_source=chatgpt.com)

2. Crie uma aplicação
3. Vá em:

   * `Bot`
   * `Reset Token`
4. Copie o token

---

# Como obter o ID do Canal

No Discord:

1. Ative o modo desenvolvedor
2. Clique com botão direito no canal
3. Copie o ID

---

# Executando o Bot

```bash
python main.py
```

---

# Exemplo de Notificação

## Embed enviado:

```yaml
PROMOÇÃO 70% OFF

RTX 4070 TI ASUS

De: R$ 5.499,90
Por: R$ 3.199,90
Desconto: 70%
```

Com:

* imagem do produto
* botão clicável
* link direto para compra

---

# Fluxo de Funcionamento

```text
Bot inicia
   ↓
Selenium abre TerabyteShop
   ↓
Coleta produtos em promoção
   ↓
Filtra descontos >= 50%
   ↓
Monta embed
   ↓
Envia para o Discord
   ↓
Repete a cada 10 minutos
```

---

# Melhorias Futuras

* Sistema anti-duplicação persistente
* Banco de dados SQLite
* Logs estruturados
* Dockerização
* Deploy em VPS
* Notificação por categorias
* Slash commands
* Painel web administrativo
* Proxy rotation
* Tratamento avançado de rate limit

---

# Observações Técnicas

## Headless Mode

O navegador roda em modo invisível:

```python
chrome_options.add_argument("--headless")
```

Ideal para:

* VPS
* Docker
* Linux Server

---

## User-Agent Customizado

Evita bloqueios simples de scraping:

```python
chrome_options.add_argument(
    "--user-agent=Mozilla/5.0 ..."
)
```

---

## Processamento Assíncrono

O scraping é executado em thread separada:

```python
await asyncio.to_thread(coletar_promocoes)
```

Isso impede o bloqueio do loop principal do Discord.

---

# Segurança

Nunca envie:

* `.env`
* token do bot
* credenciais

Adicione ao `.gitignore`:

```gitignore
.env
venv/
__pycache__/
```

---

# Licença

Este projeto pode ser utilizado para fins educacionais e comerciais.

---

# Tecnologias Utilizadas

* [Python](https://www.python.org?utm_source=chatgpt.com)
* [discord.py](https://discordpy.readthedocs.io/en/stable/?utm_source=chatgpt.com)
* [Selenium](https://www.selenium.dev?utm_source=chatgpt.com)
* [webdriver-manager](https://pypi.org/project/webdriver-manager/?utm_source=chatgpt.com)
* [python-dotenv](https://pypi.org/project/python-dotenv/?utm_source=chatgpt.com)
