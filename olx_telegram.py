"""
OLX Monitor - Versão Telegram
Monitora anúncios na OLX e envia alertas pelo Telegram
"""
import time
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class OLXMonitorTelegram:
    def __init__(self, search_term, max_price, telegram_token, telegram_chat_id):
        """
        Inicializa o monitor da OLX com Telegram
        
        Args:
            search_term (str): Termo de busca (ex: "cidade continental")
            max_price (int): Preço máximo em reais
            telegram_token (str): Token do bot do Telegram
            telegram_chat_id (str): ID do chat para enviar mensagens
        """
        self.search_term = search_term
        self.max_price = max_price
        self.telegram_token = telegram_token
        self.telegram_chat_id = telegram_chat_id
        self.base_url = "https://www.olx.com.br"
        self.seen_ads = set()
        self.telegram_api_url = f"https://api.telegram.org/bot{telegram_token}"
        
    def setup_driver(self):
        """Configura o driver do Selenium"""
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        driver = webdriver.Chrome(options=chrome_options)
        return driver
    
    def build_search_url(self):
        """Constrói a URL de busca com filtros"""
        # URL correta para OLX Brasil - Espírito Santo
        # Formato: https://www.olx.com.br/estado-es?pe=650&q=cidade%20continental
        search_formatted = self.search_term.replace(" ", "%20")
        url = f"{self.base_url}/estado-es?pe={self.max_price}&q={search_formatted}"
        return url
    
    def parse_time_posted(self, time_text):
        """
        Converte o texto de tempo da OLX para datetime
        """
        now = datetime.now()
        
        if "minuto" in time_text.lower():
            minutes = int(re.search(r'\d+', time_text).group())
            return now - timedelta(minutes=minutes)
        elif "hora" in time_text.lower():
            hours = int(re.search(r'\d+', time_text).group())
            return now - timedelta(hours=hours)
        elif "hoje" in time_text.lower():
            return now - timedelta(hours=1)
        elif "ontem" in time_text.lower():
            return now - timedelta(days=1)
        else:
            return now - timedelta(days=30)
    
    def get_recent_ads(self):
        """
        Busca anúncios recentes (últimos 10 minutos)
        """
        driver = self.setup_driver()
        recent_ads = []
        
        try:
            url = self.build_search_url()
            print(f"Acessando: {url}")
            driver.get(url)
            
            time.sleep(3)
            
            # Fecha popup de cookies
            try:
                cookie_button = driver.find_element(By.ID, "onetrust-accept-btn-handler")
                cookie_button.click()
                time.sleep(1)
            except:
                pass
            
            # Busca todos os anúncios
            ads = driver.find_elements(By.CSS_SELECTOR, '[data-cy="l-card"]')
            
            print(f"Encontrados {len(ads)} anúncios")
            
            for ad in ads:
                try:
                    title_element = ad.find_element(By.CSS_SELECTOR, '[data-cy="ad-card-title"]')
                    title = title_element.text
                    link = title_element.find_element(By.XPATH, './..').get_attribute('href')
                    
                    try:
                        price = ad.find_element(By.CSS_SELECTOR, '[data-cy="ad-card-price"]').text
                    except:
                        price = "Preço não disponível"
                    
                    try:
                        time_posted_text = ad.find_element(By.CSS_SELECTOR, '[data-cy="ad-card-date"]').text
                        time_posted = self.parse_time_posted(time_posted_text)
                    except:
                        time_posted_text = "Desconhecido"
                        time_posted = datetime.now() - timedelta(days=1)
                    
                    try:
                        location = ad.find_element(By.CSS_SELECTOR, '[data-cy="ad-card-location"]').text
                    except:
                        location = "Localização não disponível"
                    
                    # Verifica se foi publicado nos últimos 10 minutos
                    time_diff = datetime.now() - time_posted
                    if time_diff.total_seconds() <= 600:  # 10 minutos
                        ad_data = {
                            'title': title,
                            'link': link,
                            'price': price,
                            'time_posted': time_posted_text,
                            'location': location
                        }
                        
                        if link not in self.seen_ads:
                            recent_ads.append(ad_data)
                            self.seen_ads.add(link)
                            print(f"✅ Novo anúncio encontrado: {title}")
                
                except Exception as e:
                    print(f"Erro ao processar anúncio: {e}")
                    continue
            
        except Exception as e:
            print(f"Erro ao buscar anúncios: {e}")
        finally:
            driver.quit()
        
        return recent_ads
    
    def send_telegram_message(self, message, parse_mode="HTML"):
        """
        Envia mensagem via Telegram
        """
        try:
            url = f"{self.telegram_api_url}/sendMessage"
            data = {
                "chat_id": self.telegram_chat_id,
                "text": message,
                "parse_mode": parse_mode,
                "disable_web_page_preview": False
            }
            
            response = requests.post(url, data=data, timeout=10)
            
            if response.status_code == 200:
                print("✅ Mensagem enviada com sucesso!")
                return True
            else:
                print(f"❌ Erro ao enviar mensagem: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Erro ao enviar mensagem: {e}")
            return False
    
    def format_ad_message(self, ads):
        """
        Formata a mensagem com os anúncios
        """
        if not ads:
            return None
        
        message = f"🏠 <b>Novos anúncios OLX - {self.search_term}</b>\n"
        message += f"💰 Filtro: até R$ {self.max_price}\n"
        message += f"📅 {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n"
        
        for i, ad in enumerate(ads, 1):
            message += f"<b>{i}. {ad['title']}</b>\n"
            message += f"💵 Preço: {ad['price']}\n"
            message += f"📍 Local: {ad['location']}\n"
            message += f"🕒 Publicado: {ad['time_posted']}\n"
            message += f"🔗 <a href='{ad['link']}'>Ver anúncio</a>\n\n"
        
        return message
    
    def notify_new_ads(self, ads):
        """
        Notifica sobre novos anúncios
        """
        if not ads:
            print("Nenhum anúncio novo para enviar")
            return
        
        message = self.format_ad_message(ads)
        if message:
            self.send_telegram_message(message)
    
    def test_connection(self):
        """
        Testa a conexão com o Telegram
        """
        print("🔍 Testando conexão com Telegram...")
        message = f"✅ Bot conectado!\n\n🤖 Monitor OLX ativado\n🔍 Busca: {self.search_term}\n💰 Preço máx: R$ {self.max_price}"
        
        if self.send_telegram_message(message):
            print("✅ Bot configurado corretamente!")
            return True
        else:
            print("❌ Erro na configuração do bot")
            return False
    
    def monitor(self, interval=300):
        """
        Monitora continuamente a OLX
        
        Args:
            interval (int): Intervalo entre verificações em segundos
        """
        print(f"\n{'='*50}")
        print(f"🚀 MONITOR OLX TELEGRAM INICIADO")
        print(f"{'='*50}")
        print(f"🔍 Busca: {self.search_term}")
        print(f"💰 Preço máximo: R$ {self.max_price}")
        print(f"⏱️  Intervalo: {interval} segundos ({interval//60} minutos)")
        print(f"📱 Telegram Chat ID: {self.telegram_chat_id}")
        print(f"{'='*50}\n")
        
        # Testa conexão
        if not self.test_connection():
            print("❌ Não foi possível conectar ao Telegram. Verifique as configurações.")
            return
        
        print("\n🔄 Iniciando monitoramento...\n")
        
        while True:
            try:
                timestamp = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
                print(f"\n[{timestamp}] 🔍 Verificando novos anúncios...")
                
                ads = self.get_recent_ads()
                
                if ads:
                    print(f"🎉 Encontrados {len(ads)} novos anúncios!")
                    self.notify_new_ads(ads)
                else:
                    print("📭 Nenhum anúncio novo nos últimos 10 minutos")
                
                print(f"⏳ Aguardando {interval} segundos até a próxima verificação...")
                time.sleep(interval)
                
            except KeyboardInterrupt:
                print("\n\n⛔ Monitoramento interrompido pelo usuário")
                self.send_telegram_message("⛔ Monitor OLX desativado")
                break
            except Exception as e:
                print(f"❌ Erro no monitoramento: {e}")
                print(f"🔄 Tentando novamente em {interval} segundos...")
                time.sleep(interval)


def main():
    """Função principal"""
    
    # ==========================================
    # 🔧 CONFIGURAÇÕES - Importa do arquivo config.py
    # ==========================================
    
    try:
        import config
        SEARCH_TERM = config.SEARCH_TERM
        MAX_PRICE = config.MAX_PRICE
        TELEGRAM_BOT_TOKEN = config.TELEGRAM_BOT_TOKEN
        TELEGRAM_CHAT_ID = config.TELEGRAM_CHAT_ID
        CHECK_INTERVAL = config.CHECK_INTERVAL
        print("✅ Configurações carregadas de config.py")
    except ImportError:
        print("❌ ERRO: Arquivo config.py não encontrado!")
        print("📖 Copie config_example.py para config.py e preencha com suas informações")
        return
    except AttributeError as e:
        print(f"❌ ERRO: Falta configuração no config.py: {e}")
        print("📖 Verifique se todas as variáveis estão definidas no config.py")
        return
    
    # ==========================================
    
    # Validações
    if TELEGRAM_BOT_TOKEN == "SEU_TOKEN_AQUI" or TELEGRAM_CHAT_ID == "SEU_CHAT_ID_AQUI":
        print("❌ ERRO: Você precisa configurar o Token e Chat ID no arquivo config.py!")
        print("📖 Edite o arquivo config.py com suas credenciais")
        return
    
    # Cria e inicia o monitor
    monitor = OLXMonitorTelegram(SEARCH_TERM, MAX_PRICE, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)
    
    # Opção 1: Verificar uma vez
    # ads = monitor.get_recent_ads()
    # monitor.notify_new_ads(ads)
    
    # Opção 2: Monitorar continuamente
    monitor.monitor(interval=CHECK_INTERVAL)


if __name__ == "__main__":
    main()
