# 🤖 Contexto do Projeto - Para Continuação por IA

> **Data de criação:** 21/11/2025  
> **Desenvolvedor:** Victor (chapuleta)  
> **Repositório:** https://github.com/chapuleta/olx-monitor

---

## 📋 RESUMO DO PROJETO

Monitor automático de anúncios da **OLX Brasil** que:
- Busca por "cidade continental" no estado do Espírito Santo
- Filtra anúncios com preço máximo de R$ 650
- Detecta anúncios publicados nos últimos 10 minutos
- Envia notificações instantâneas via **Telegram Bot**
- Usa **Selenium + BeautifulSoup** para scraping

---

## ✅ ESTADO ATUAL DO PROJETO

### Funcionalidades Implementadas:
- ✅ Scraping da OLX Brasil usando Selenium
- ✅ Integração com Telegram Bot (API oficial)
- ✅ Detecção de anúncios novos (últimos 10 minutos)
- ✅ Notificações formatadas em HTML via Telegram
- ✅ Configurações separadas em arquivo `config.py`
- ✅ Segurança: tokens protegidos no `.gitignore`
- ✅ Monitoramento contínuo com intervalo configurável (padrão: 5 min)
- ✅ Repositório GitHub público criado e funcionando

### Arquivos Principais:
```
olx_monitor/
├── olx_telegram.py          # Código principal (FUNCIONAL)
├── config.py                # Configurações (NÃO vai pro GitHub)
├── config_example.py        # Exemplo de configuração
├── requirements_telegram.txt # Dependências
├── README.md                # Documentação principal
├── README_TELEGRAM.md       # Guia detalhado Telegram
├── QUICKSTART.md            # Início rápido
└── .gitignore              # Proteção de credenciais
```

### URL da OLX Utilizada:
```
https://www.olx.com.br/estado-es?pe=650&q=cidade%20continental
```
- Estado: Espírito Santo (ES)
- Preço máximo (pe): 650 reais
- Busca (q): cidade continental

---

## 🔧 CONFIGURAÇÕES ATUAIS

### Telegram Bot:
- **Token:** Armazenado em `config.py` (protegido)
- **Chat ID:** Armazenado em `config.py` (protegido)
- **Bot configurado e funcional:** ✅

### Parâmetros de Busca:
```python
SEARCH_TERM = "cidade continental"
MAX_PRICE = 650  # Reais
CHECK_INTERVAL = 300  # 5 minutos
```

### Tecnologias:
- Python 3.x
- Selenium 4.15.2
- BeautifulSoup4 4.12.2
- Requests 2.31.0
- Telegram Bot API (via requests)

---

## 🎯 PREFERÊNCIAS DO USUÁRIO

### ✅ O que o usuário QUER:
1. **Monitoramento 24/7 SEM precisar deixar o PC ligado**
2. **Solução 100% GRATUITA (free tier, não trial)**
3. **SEM cadastro de cartão de crédito**
4. **Notificações via Telegram** (não WhatsApp)
5. **Código no GitHub** (já feito)

### ❌ O que o usuário NÃO quer:
- ❌ Deixar PC ligado 24/7
- ❌ Pagar por serviços
- ❌ Cadastrar cartão de crédito
- ❌ Usar WhatsApp (escolheu Telegram por ser mais adequado para cloud)

### 💡 Preferências Técnicas:
- Prefere soluções simples e diretas
- Quer entender o que está acontecendo
- Valoriza segurança (tokens protegidos)
- Usuário brasileiro (timezone, idioma PT-BR)

---

## 🚀 PRÓXIMOS PASSOS (PLANEJADOS)

### 1. **CRIAR VERSÃO SEM SELENIUM (PRIORITÁRIO)**

**Razão:** PythonAnywhere (free tier) não suporta Selenium.

**Tarefa:**
- Criar `olx_telegram_light.py` usando APENAS `requests` + `BeautifulSoup`
- Fazer parsing direto do HTML da OLX
- Adaptar seletores CSS para versão sem Selenium
- Manter mesma funcionalidade
- Testar e validar

**Benefícios:**
- ✅ Mais leve e rápido
- ✅ Funciona no PythonAnywhere grátis
- ✅ Menor consumo de recursos
- ✅ Mais estável

### 2. **DEPLOY NO PYTHONANYWHERE**

**Plataforma escolhida:** PythonAnywhere
- ✅ 100% grátis para sempre
- ✅ NÃO pede cartão de crédito
- ✅ Perfeito para scripts Python
- ✅ Suporta tarefas agendadas (scheduled tasks)

**Passos necessários:**
1. Adaptar código para ambiente PythonAnywhere
2. Criar tutorial de deploy
3. Configurar scheduled task (rodar a cada 5-10 min)
4. Testar monitoramento 24/7

**Limitações conhecidas:**
- ⚠️ Selenium NÃO funciona no free tier
- ⚠️ Por isso precisa da versão light

### 3. **MELHORIAS FUTURAS (Sugestões)**

**Funcionalidades:**
- [ ] Múltiplos termos de busca
- [ ] Notificação com imagem do anúncio
- [ ] Filtros adicionais (localização, tipo de imóvel)
- [ ] Dashboard web simples
- [ ] Logs de anúncios encontrados
- [ ] Estatísticas (quantos anúncios por dia, etc)

**Otimizações:**
- [ ] Cache de anúncios já vistos (persistente)
- [ ] Retry automático em caso de erro
- [ ] Health check do bot
- [ ] Notificação se o monitor parar

---

## 🔍 DETALHES TÉCNICOS IMPORTANTES

### Seletores CSS da OLX (Selenium):
```python
Anúncios: '[data-cy="l-card"]'
Título: '[data-cy="ad-card-title"]'
Preço: '[data-cy="ad-card-price"]'
Data: '[data-cy="ad-card-date"]'
Localização: '[data-cy="ad-card-location"]'
Popup cookies: '#onetrust-accept-btn-handler'
```

### Parsing de Tempo:
A OLX usa textos como:
- "Há 5 minutos"
- "Há 1 hora"
- "Hoje"
- "Ontem"

O código converte isso para datetime para filtrar últimos 10 min.

### Formato de Notificação Telegram:
```
🏠 Novos anúncios OLX - cidade continental
💰 Filtro: até R$ 650
📅 21/11/2025 14:30

1. [Título do Anúncio]
💵 Preço: R$ XXX
📍 Local: [Cidade]
🕒 Publicado: Há X minutos
🔗 [Link clicável]
```

### Estrutura da Classe Principal:
```python
class OLXMonitorTelegram:
    - __init__(): Inicialização
    - setup_driver(): Configura Selenium
    - build_search_url(): Monta URL da OLX
    - parse_time_posted(): Converte tempo em datetime
    - get_recent_ads(): Busca e filtra anúncios
    - send_telegram_message(): Envia via API
    - format_ad_message(): Formata mensagem HTML
    - notify_new_ads(): Orquestra notificação
    - test_connection(): Testa bot ao iniciar
    - monitor(): Loop principal de monitoramento
```

---

## 🐛 PROBLEMAS CONHECIDOS

### 1. **Seletores CSS podem mudar**
A OLX pode atualizar o site e quebrar os seletores.
**Solução:** Testar regularmente e atualizar seletores.

### 2. **Rate limiting**
Acessar a OLX muito frequentemente pode gerar bloqueio.
**Solução atual:** Intervalo mínimo de 5 minutos.

### 3. **ChromeDriver versão**
Precisa corresponder à versão do Chrome instalado.
**Solução:** Usar `webdriver-manager` (já implementado).

### 4. **Timezone**
Código usa datetime local.
**Consideração:** Usuário está no Brasil (timezone adequado).

---

## 📊 MÉTRICAS DE SUCESSO

- ✅ Código funcionando localmente
- ✅ Bot Telegram respondendo
- ✅ Repositório GitHub criado
- ⏳ Deploy em cloud 24/7 (próximo passo)
- ⏳ Versão light sem Selenium (próximo passo)

---

## 🔐 SEGURANÇA

### Implementado:
- ✅ Tokens em `config.py` separado
- ✅ `config.py` no `.gitignore`
- ✅ Apenas `config_example.py` no GitHub
- ✅ README com instruções claras de segurança

### Importante:
- **NUNCA** commitar `config.py`
- Token do bot = senha (tratar como tal)
- Se token vazar, revogar no BotFather

---

## 💬 INTERAÇÕES IMPORTANTES COM O USUÁRIO

1. **Usuário confundiu**: Pensou que Telegram eliminaria necessidade de PC ligado
   - **Esclarecido**: Telegram facilita cloud deployment, mas código precisa rodar em algum lugar
   
2. **Usuário corrigiu URL**: Forneceu URL correta da OLX Brasil
   - Original (errado): OLX Portugal
   - Correto: `https://www.olx.com.br/estado-es?pe=650&q=cidade%20continental`

3. **Segurança foi prioridade**: Usuário quis garantir tokens protegidos antes do GitHub
   - Implementamos sistema de `config.py` separado

4. **Preferência por free tier**: Deixou claro que não quer trial, quer serviço grátis permanente
   - Escolhido: PythonAnywhere

---

## 🎓 APRENDIZADOS DO PROJETO

1. **Telegram >> WhatsApp** para automação/cloud
2. **Selenium é pesado** - versão light necessária para free tiers
3. **Separar configs** é essencial para segurança
4. **GitHub CLI** facilita muito o deploy
5. **Usuário valoriza** clareza e segurança

---

## 📝 NOTAS PARA A PRÓXIMA IA

### Ao continuar este projeto:

1. **Priorize** criar a versão light (sem Selenium) primeiro
2. **Mantenha** o estilo de código limpo e comentado
3. **Documente** tudo no README
4. **Teste** antes de committar
5. **Pergunte** se tiver dúvidas sobre preferências
6. **Seja direto**: usuário prefere ação a explicação longa
7. **Use emojis** moderadamente (usuário parece gostar)
8. **Fale português BR** (não PT-PT)

### Comandos úteis já usados:
```bash
# Rodar localmente
python olx_telegram.py

# Git
git status
git add .
git commit -m "mensagem"
git push

# GitHub CLI
gh repo create
gh auth status
```

### Arquivos que NUNCA devem ir pro GitHub:
- `config.py`
- `*.key`
- `*.token`
- `.env`

### Próxima sessão deve começar com:
1. Verificar se código ainda funciona
2. Perguntar se quer continuar com deploy no PythonAnywhere
3. Ou se há outras prioridades

---

## 🔗 LINKS IMPORTANTES

- **Repositório:** https://github.com/chapuleta/olx-monitor
- **OLX Brasil:** https://www.olx.com.br
- **URL de busca:** https://www.olx.com.br/estado-es?pe=650&q=cidade%20continental
- **Telegram Bot API:** https://core.telegram.org/bots/api
- **PythonAnywhere:** https://www.pythonanywhere.com

---

## ✨ CONTEXTO EMOCIONAL

- Usuário está **animado** com o projeto
- Quer que funcione **24/7 rapidamente**
- Valoriza **praticidade** e **clareza**
- Confia nas recomendações dadas
- Gosta de **entender** o que está acontecendo
- Brasileiro, provável fuso UTC-3 ou UTC-4

---

**Última atualização:** 21/11/2025 01:15 BRT  
**Status:** ✅ Projeto funcional, aguardando deploy em cloud  
**Próximo passo:** Criar versão light e fazer deploy no PythonAnywhere

---

_Este arquivo deve ser atualizado sempre que houver mudanças significativas no projeto._
