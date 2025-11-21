# 🤖 Monitor OLX com Telegram

Monitor automático de anúncios da OLX que envia notificações pelo Telegram quando encontra novos anúncios.

## 🎯 Funcionalidades

- ✅ Busca automática na OLX
- ✅ Filtro de preço máximo
- ✅ Detecta anúncios dos últimos 10 minutos
- ✅ Notificações via Telegram
- ✅ Monitoramento contínuo
- ✅ Links clicáveis diretos para os anúncios

## 📋 Requisitos

- Python 3.8+
- Google Chrome instalado
- Conta no Telegram

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/olx_monitor.git
cd olx_monitor
```

### 2. Instale as dependências

```bash
pip install -r requirements_telegram.txt
```

### 3. Configure o Telegram Bot

#### Criar o Bot:
1. Abra o Telegram
2. Procure por `@BotFather`
3. Envie `/newbot`
4. Siga as instruções e copie o **Token**

#### Obter seu Chat ID:
1. Procure por `@userinfobot` no Telegram
2. Copie o **ID** que ele mostrar

### 4. Configure suas credenciais

```bash
# Copie o arquivo de exemplo
cp config_example.py config.py

# Edite config.py com suas informações
# (Use seu editor de texto favorito)
```

Edite `config.py`:
```python
TELEGRAM_BOT_TOKEN = "seu_token_aqui"
TELEGRAM_CHAT_ID = "seu_chat_id_aqui"
SEARCH_TERM = "cidade continental"
MAX_PRICE = 650
CHECK_INTERVAL = 300
```

## ▶️ Como Usar

### Executar localmente

```bash
python olx_telegram.py
```

O programa irá:
1. Testar a conexão com o Telegram
2. Enviar uma mensagem de confirmação
3. Começar a monitorar a OLX
4. Enviar notificações quando encontrar novos anúncios

### Parar o programa

Pressione `Ctrl+C` no terminal

## 📱 Exemplo de Notificação

Você receberá mensagens assim no Telegram:

```
🏠 Novos anúncios OLX - cidade continental
💰 Filtro: até R$ 650
📅 21/11/2025 14:30

1. T2 Cidade Continental
💵 Preço: R$ 600
📍 Local: Loures
🕒 Publicado: Há 5 minutos
🔗 Ver anúncio
```

## 🔧 Personalização

Edite o arquivo `config.py`:

```python
# Termo de busca
SEARCH_TERM = "cidade continental"

# Preço máximo
MAX_PRICE = 650

# Intervalo entre verificações (em segundos)
CHECK_INTERVAL = 300  # 5 minutos
```

### Sugestões de intervalos:
- `180` = 3 minutos
- `300` = 5 minutos (recomendado)
- `600` = 10 minutos

## 📁 Estrutura do Projeto

```
olx_monitor/
├── olx_telegram.py          # Programa principal
├── config.py                # Suas configurações (NÃO commitado)
├── config_example.py        # Exemplo de configuração
├── requirements_telegram.txt # Dependências
├── README.md                # Este arquivo
├── README_TELEGRAM.md       # Guia detalhado do Telegram
├── QUICKSTART.md            # Guia rápido
└── .gitignore              # Arquivos ignorados pelo Git
```

## 🌐 Rodar 24/7 na Nuvem

O programa precisa estar rodando para funcionar. Para ter monitoramento 24/7:

### Opções gratuitas:
- **PythonAnywhere** (recomendado)
- **Render**
- **Railway**

Veja o guia completo em `README_TELEGRAM.md`

## 🔒 Segurança

⚠️ **NUNCA compartilhe seu token do bot!**

- O arquivo `config.py` está no `.gitignore` e **não será commitado**
- Use `config_example.py` como referência
- Seu token é como uma senha - mantenha em segredo

## ❓ Problemas Comuns

### "Chat not found"
- Você precisa iniciar conversa com o bot primeiro
- Procure o bot no Telegram e clique em "START"

### "Unauthorized"
- Token incorreto
- Copie novamente do BotFather

### ChromeDriver não encontrado
```bash
pip install webdriver-manager
```

## 📝 Licença

Este projeto é para uso pessoal e educacional.

## 🤝 Contribuindo

Pull requests são bem-vindos! Para mudanças grandes, abra uma issue primeiro.

## 📞 Suporte

Leia a documentação completa em:
- `README_TELEGRAM.md` - Guia completo
- `QUICKSTART.md` - Início rápido

---

**Desenvolvido com ❤️ para facilitar sua busca na OLX**
