from discord import *
from discord.app_commands import commands
from discord.ext import commands
from dotenv import load_dotenv
from os import *
load_dotenv()

print("Lancement du bot")
bot = commands.Bot(command_prefix='!',intents=Intents.all())

@bot.event
async def on_ready():
    print("Bot allumé!")
    try:
        synced = await bot.tree.sync()
        print(f"Nombre de fonction {len(synced)}")
    except Exception as e:
        print(e)

@bot.event
async def on_message(message: Message):
    #Empêcher le bot de se déclencher lui-même
    if message.author.bot:
        return

    if message.content.lower() == 'bonjour':
        channel = message.author
        await channel.send("Bonjour !Comment tu vas ?")
    elif message.content.lower() == 'bienvenue':
        welcome_channel = bot.get_channel(1412020576788152490)
        await welcome_channel.send("Bienvenue")

@bot.tree.command(name='warguy', description="Envoyer une alerte à quelqu'un")
async def warguy(interaction: Interaction, member: Member):
    await interaction.response.send_message("Alerte envoyé!")
    await member.send("Attention ! Tu as reçu une alerte!")

@bot.tree.command(name='embed', description="Afficher un embed")
async def warguy(interaction: Interaction):
    embed = Embed(
        title="Embed",
        description="Description de l'embed",
        color=Color.blue()
    )
    embed.add_field(name='Python', value="Apprendre le Python en s'amusant", inline=False)
    embed.add_field(name='Web (HTML, CSS, JS)', value="Apprendre le Web en s'amusant", inline=False)
    await interaction.response.send_message(embed=embed)



@bot.tree.command(name='banguy', description="Banir quelqu'un")
async def warguy(interaction: Interaction, member: Member):
    await interaction.response.send_message("Ban envoyé!")
    await member.ban(reason="Tu n'es pas abonner")
    await member.send("Tu as été ban.")

@bot.tree.command(name="python", description="Affiche la page d'accueil de python")
async def python(interaction: Interaction):
    await interaction.response.send_message("Voici le lien de Python : https://www.python.org/")

bot.run(getenv('DISCORD_TOKEN'))