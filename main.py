import asyncio
import os
from time import sleep

import discord
from discord.ext import tasks

#Carregar variaveis de Ambiente
from dotenv import load_dotenv
load_dotenv()
#Imports do selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

BOT_TOKEN = os.getenv("BOT_TOKEN")
DISOCRD_CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID"))

link_enviados = set()

#configurar o nosso driver
def configurar_driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox") #
    chrome_options.add_argument("--disable-dev-shm-usage") #
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:137.0) Gecko/20100101 Firefox/137.0")
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=chrome_options)

def coletar_promocoes():
    driver = configurar_driver()
    promocoes_novas = []
    url = "https://www.terabyteshop.com.br/promocoes"
    driver.get(url)
    sleep(5)

    try:
        produtos = driver.find_elements(By.CLASS_NAME, "product-item")
        print(f"Analisando {len(produtos)} produtos...")

        for produto in produtos:
            try:
                percent_text = produto.find_element(By.CLASS_NAME, "number").text
                texto_formatado = percent_text.replace("%", "")
                percent_value = int(texto_formatado)

                if percent_value >= 50:
                    nome = produto.find_element(By.CLASS_NAME, "product-item__name").text
                    valor_antigo = produto.find_element(By.CLASS_NAME, "product-item__old-price").find_element(By.TAG_NAME, "span").text
                    valor_novo = produto.find_element(By.CLASS_NAME, "product-item__new-price").find_element(By.TAG_NAME, "span").text
                    link = produto.find_element(By.CLASS_NAME, "product-item__name").get_attribute("href")
                    imagem_url = produto.find_element(By.CLASS_NAME, "image-thumbnail").get_attribute("src")

                    promocoes_novas.append(
                        {
                            "nome": nome,
                            "antigo": valor_antigo,
                            "novo": valor_novo,
                            "porcentagem": percent_value,
                            "link": link,
                            "imagem_url": imagem_url
                        }
                    )          
            
            except:
                continue

    finally:
        driver.quit()
    
    return promocoes_novas


def cor_embed_por_promocao(porcentagem):
    if porcentagem > 80:
        return discord.Color.red()
    if porcentagem > 70:
        return discord.Color.orange()
    return discord.Color.purple()

async def enviar_discord_embed(canal, nome, antigo, novo, porcentagem, link, imagem_url):
    embed = discord.Embed(
        title=f"PROMOÇÃO {porcentagem}% OFF",
        description=nome,
        color=cor_embed_por_promocao(porcentagem),
        url=link
    )
    embed.add_field(name="De: ", value=antigo, inline=True)
    embed.add_field(name="Por: ", value=novo, inline=True)
    embed.add_field(name="Desconto: ", value=f"{porcentagem}%", inline=True)
    embed.set_footer(text="Promo")

    if imagem_url:
        embed.set_image(url=imagem_url)
    
    view=discord.ui.View()
    view.add_item(discord.ui.Button(label="Abrir", url=link))

    await canal.send(embed=embed, view=view)
    print(f"Notificacao enviada no Discord! {nome}")
class PromoBot(discord.Client):

    async def setup_hook(self):
        self.monitoramento.start()

    @tasks.loop(minutes=10)
    async def monitoramento(self):
        canal = await self.fetch_channel(DISOCRD_CHANNEL_ID)
        try:
            promocoes = await asyncio.to_thread(coletar_promocoes)
            for promocao in promocoes:
                await enviar_discord_embed(canal=canal, **promocao)
                link_enviados.add(promocao["link"])

        except Exception as e:
            print(f"Erro no monitoramento: {e}")

if __name__ == "__main__":
    intents = discord.Intents.default()
    disco = PromoBot(intents=intents)
    disco.run(BOT_TOKEN)