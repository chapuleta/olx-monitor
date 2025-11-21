# 🤖 Como Configurar o Bot do Telegram

Siga este guia passo a passo para configurar seu bot do Telegram.

---

## 📱 Passo 1: Criar o Bot no Telegram

1. **Abra o Telegram** no seu celular ou computador

2. **Procure por:** `@BotFather`
   - É o bot oficial do Telegram para criar bots
   - Tem uma marca de verificação azul ✓

3. **Inicie conversa** e envie o comando:
   ```
   /newbot
   ```

4. **Escolha um nome** para seu bot (ex: "Monitor OLX")

5. **Escolha um username** que termine com "bot" (ex: "meu_monitor_olx_bot")

6. **Copie o Token** que o BotFather enviará
   - Será algo como: `7234567890:AAHdqTcvCH1vGWJxfSeofSAs0K5PALDsaw`
   - ⚠️ **GUARDE BEM ESSE TOKEN!**

---

## 🆔 Passo 2: Obter seu Chat ID

### Opção A: Usando outro bot (MAIS FÁCIL)

1. **Procure por:** `@userinfobot` no Telegram

2. **Inicie conversa** ou envie qualquer mensagem

3. **Copie o número** que ele mostrar como "Id"
   - Será algo como: `123456789`

### Opção B: Usando API do Telegram

1. **Inicie conversa** com seu bot (procure pelo username que você criou)

2. **Envie qualquer mensagem** para o bot (ex: "Olá")

3. **Abra no navegador:**
   ```
   https://api.telegram.org/botSEU_TOKEN/getUpdates
   ```
   Substitua `SEU_TOKEN` pelo token que você copiou

4. **Procure por** `"chat":{"id":` e copie o número

---

## ⚙️ Passo 3: Configurar o Script

1. **Abra o arquivo** `olx_telegram.py`

2. **Localize estas linhas** (por volta da linha 235):
   ```python
   TELEGRAM_BOT_TOKEN = "SEU_TOKEN_AQUI"
   TELEGRAM_CHAT_ID = "SEU_CHAT_ID_AQUI"
   ```

3. **Substitua pelos seus valores:**
   ```python
   TELEGRAM_BOT_TOKEN = "7234567890:AAHdqTcvCH1vGWJxfSeofSAs0K5PALDsaw"
   TELEGRAM_CHAT_ID = "123456789"
   ```

4. **Salve o arquivo**

---

## 🚀 Passo 4: Instalar Dependências

Abra o PowerShell e execute:

```powershell
cd C:\Users\victo\olx_monitor
pip install -r requirements_telegram.txt
```

---

## ▶️ Passo 5: Executar

```powershell
python olx_telegram.py
```

### O que vai acontecer:

1. ✅ O programa vai testar a conexão
2. 📱 Você receberá uma mensagem no Telegram confirmando
3. 🔍 O programa começará a monitorar a OLX
4. 🔔 Quando encontrar anúncios novos, enviará notificações

---

## 📋 Exemplo de Mensagem que Você Receberá

```
🏠 Novos anúncios OLX - cidade continental
💰 Filtro: até 650€
📅 21/11/2025 14:30

1. T2 Cidade Continental
💵 Preço: 600€
📍 Local: Loures
🕒 Publicado: Há 5 minutos
🔗 Ver anúncio

2. Apartamento T1 renovado
💵 Preço: 550€
📍 Local: Loures
🕒 Publicado: Há 8 minutos
🔗 Ver anúncio
```

---

## 🔧 Personalização

### Alterar termo de busca e preço:

No arquivo `olx_telegram.py`:
```python
SEARCH_TERM = "cidade continental"  # Altere aqui
MAX_PRICE = 650                     # Altere aqui
```

### Alterar intervalo de verificação:

```python
CHECK_INTERVAL = 300  # 300 segundos = 5 minutos
```

Sugestões:
- `180` = 3 minutos
- `300` = 5 minutos (recomendado)
- `600` = 10 minutos
- `900` = 15 minutos

### Alterar tempo de anúncios recentes:

Na linha ~122, altere:
```python
if time_diff.total_seconds() <= 600:  # 600 segundos = 10 minutos
```

---

## ❓ Problemas Comuns

### "Unauthorized" ou erro 401
- ❌ Token do bot está incorreto
- ✅ Copie novamente do BotFather

### "Chat not found" ou erro 400
- ❌ Chat ID está incorreto
- ✅ Verifique com @userinfobot
- ✅ Certifique-se de ter enviado pelo menos 1 mensagem para o bot

### "No module named 'selenium'"
```powershell
pip install -r requirements_telegram.txt
```

### ChromeDriver não encontrado
```powershell
pip install webdriver-manager
```

---

## 🌐 Rodar 24/7 em Servidor Cloud

### PythonAnywhere (Recomendado para iniciantes)

1. Crie conta em: https://www.pythonanywhere.com
2. Faça upload do código
3. Configure como "scheduled task" ou "always-on task"
4. Plano gratuito tem limitações, mas funciona!

### Heroku

1. Crie conta em: https://heroku.com
2. Instale Heroku CLI
3. Deploy o código
4. Configure os buildpacks do Chrome

### Google Cloud / AWS

1. Crie uma VM Linux pequena
2. Instale Python e dependências
3. Configure como serviço (systemd)
4. Deixe rodando 24/7

---

## 🔒 Segurança

⚠️ **NUNCA compartilhe seu token do bot!**
- É como uma senha
- Quem tiver o token pode controlar seu bot
- Se vazar, use `/revoke` no BotFather para gerar novo

---

## 📞 Precisa de Ajuda?

Se tiver problemas:
1. Verifique se seguiu todos os passos
2. Confirme que Token e Chat ID estão corretos
3. Teste a conexão com internet
4. Verifique se o Chrome está instalado

---

## ✅ Checklist Final

- [ ] Bot criado no BotFather
- [ ] Token copiado
- [ ] Chat ID obtido
- [ ] Configurações alteradas no código
- [ ] Dependências instaladas
- [ ] Enviou mensagem para o bot
- [ ] Executou o programa
- [ ] Recebeu mensagem de teste

**Tudo certo?** Agora é só deixar rodando! 🎉
