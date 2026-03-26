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

@bot.command()
async def falar(ctx:commands.Context, *, texto):
    await ctx.send(texto)


bot.run(TOKEN)