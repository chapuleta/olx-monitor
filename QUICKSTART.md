# 🚀 Guia Rápido - Monitor OLX com Telegram

## ⚡ Setup em 5 minutos

### 1️⃣ Instalar dependências
```powershell
cd C:\Users\victo\olx_monitor
pip install -r requirements_telegram.txt
```

### 2️⃣ Criar Bot no Telegram
1. Abra o Telegram
2. Procure: `@BotFather`
3. Envie: `/newbot`
4. Copie o **Token**

### 3️⃣ Obter Chat ID
1. Procure: `@userinfobot`
2. Copie seu **ID**

### 4️⃣ Configurar
Edite `olx_telegram.py` (linha 235):
```python
TELEGRAM_BOT_TOKEN = "cole_seu_token_aqui"
TELEGRAM_CHAT_ID = "cole_seu_id_aqui"
```

### 5️⃣ Executar
```powershell
python olx_telegram.py
```

---

## 📱 Exemplo de Notificação

Você receberá no Telegram:

```
🏠 Novos anúncios OLX - cidade continental
💰 Filtro: até 650€

1. T2 Cidade Continental
💵 Preço: 600€
📍 Local: Loures
🕒 Publicado: Há 5 minutos
🔗 Ver anúncio
```

---

## 🔧 Personalizar

```python
SEARCH_TERM = "cidade continental"  # Busca
MAX_PRICE = 650                     # Preço máximo
CHECK_INTERVAL = 300                # 5 minutos
```

---

## ❓ Problemas?

Leia: `README_TELEGRAM.md` (guia completo)

---

## ✅ Vantagens vs WhatsApp

✅ Não precisa de navegador  
✅ Mais rápido e leve  
✅ Funciona em servidores cloud  
✅ Notificações instantâneas  
✅ Pode rodar 24/7 facilmente  
✅ API oficial e confiável  

---

**Pronto!** 🎉 Seu monitor está funcionando!
