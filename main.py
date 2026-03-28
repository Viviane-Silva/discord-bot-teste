import os
import discord
from dotenv import load_dotenv
from discord.ext import commands, tasks
from datetime import time


load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(".", intents=intents)

@bot.event
async def on_ready():
    #necessario inicializar a task para funcionar
    #enviar_mensagem.start()
    print("Bot inicializado com sucesso!")

@bot.event
async def on_message(msg:discord.Mensage):
    if msg.author.bot:
        return
    await bot.process_commands(msg)
    # await msg.reply(f"O usuário {msg.author.mention} enviou uma mensagem no canal {msg.channel.name}")

@bot.event
async def on_member_join(membro:discord.Member):
    canal = bot.get_channel(1486827115151364176)
    await canal.send(f"{membro.mention} entrou no servidor")

@bot.command()
async def falar(ctx:commands.Context, *, texto):
    await ctx.send(texto)

@bot.command()
async def enviar_embed(ctx:commands.Context): 
    embedTeste = discord.Embed()
    embedTeste.title = "Título Embed"
    embedTeste.description = "Descrição teste"

    await  ctx.reply(embed=embedTeste)

# @tasks.loop(seconds=10)
# async def enviar_mensagem():
#     canal = bot.get_channel(1486827115151364176)
#     await canal.send("Mensagem teste")

@tasks.loop(time=time(15,30))
async def enviar_mensagem():
    canal = bot.get_channel(1486827115151364176)
    await canal.send("Mensagem teste horario fixo")


bot.run(TOKEN)