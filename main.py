
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from bot.db import init_db, add_profession, list_professions, create_order, list_orders

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

init_db()

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

@bot.command()
async def profissao(ctx, personagem: str, profissao: str):
    add_profession(ctx.author.id, personagem, profissao)
    await ctx.send(f"Profissão **{profissao}** registrada para {personagem}.")

@bot.command()
async def crafters(ctx, profissao: str):
    data = list_professions(profissao)
    if not data:
        await ctx.send("Nenhum crafter encontrado.")
        return
    msg = "\n".join([f"<@{d[0]}> - {d[1]}" for d in data])
    await ctx.send(msg)

@bot.command()
async def pedido(ctx, profissao: str, *, descricao: str):
    create_order(ctx.author.id, profissao, descricao)
    await ctx.send(f"Pedido criado para **{profissao}**: {descricao}")

@bot.command()
async def pedidos(ctx):
    data = list_orders()
    if not data:
        await ctx.send("Nenhum pedido.")
        return
    msg = "\n".join([f"{d[0]} - {d[1]} ({d[2]})" for d in data])
    await ctx.send(msg)

bot.run(TOKEN)
