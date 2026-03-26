import os
import discord
from dotenv import load_dotenv
from discord.ext import commands
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(".", intents=intents)

@bot.event
async def on_ready():
    print("Bot inicializado com sucesso!")

@bot.event
async def on_message(msg:discord.Mensage):
    if msg.author.bot:
        return
    await msg.reply(f"O usuário {msg.author.mention} enviou uma mensagem no canal {msg.channel.name}")

@bot.event
async def on_member_join(membro:discord.Member):
    canal = bot.get_channel(1486827115151364176)
    await canal.send(f"{membro.mention} entrou no servidor")

@bot.command()
async def falar(ctx:commands.Context, *, texto):
    await ctx.send(texto)


bot.run(TOKEN)