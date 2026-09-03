import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os


load_dotenv()
token = os.getenv('DISCORD_TOKEN')


handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)


server_role = "Subject"


@bot.event
async def on_ready():
    print(f"Bot ready -> {bot.user.name}")

     

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return 

    if "." in message.content.lower():
        # await message.delete
        await message.channel.send(f" No, {message.author.mention} ")

    

    await bot.process_commands(message)



####### THIS EVENT OVERRIDES COMMANDS ############

#@bot.event
#async def on_message(message):

#    if message.author.id == 272719125678260234:
#       await message.channel.send("You are boss") 

###################################################


@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.mention}!") 


@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=server_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned to {server_role}")
    else:
        await ctx.send("Role doesn't exist")


@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=server_role)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} has had {server_role} role removed")
    else:
        await ctx.send("Role doesn't exist")


@bot.command()
@commands.has_role(server_role)
async def welcome(ctx):
    await ctx.send("Welcome to the server!")

@welcome.error
async def welcome_error(ctx, error):
    if isinstance(error, commands.MissingRole): 
        await ctx.send("You do not have the Subject role.")





bot.run(token, log_handler=handler, log_level=logging.DEBUG)
