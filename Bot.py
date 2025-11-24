from bot_logic import gen_pass, flip_coin
import discord
from discord.ext import commands

# creacion de los permisos del bot 
permisos= discord.Intents.default()
permisos.message_content = True




# creacion del bot 
bot = commands.Bot(command_prefix="$", intents=permisos)

# creacion de evento on_ready
@bot.event
async def on_ready():
    print(f"Bot conectado como{bot.user}")

# creacion de comandos
@bot.command()
async def hola(ctx):
    await ctx.send("Hola, En que puedo ayudarte?")

@bot.command()
async def clave(ctx):
    await ctx.send(gen_pass(10))

@bot.command()
async def coin(ctx):
    await ctx.send(flip_coin())

bot.run("MTQzOTc4NTI1NDgzODg2NTk4Mg.GVw403.AZXsVFlAYXa5fn-d7IBZu36lU78hnsYd_Bd8Q8")
