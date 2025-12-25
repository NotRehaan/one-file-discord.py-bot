import discord
from discord import app_commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")
GUILD_ID = (os.getenv("DISCORD_GUILD_ID"))

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

@bot.event
async def on_ready():
    await tree.sync(guild=discord.Object(id=int(GUILD_ID))) # remove for global commands, keep for testing in one server
    print("Ready!")

@tree.command(
    name="testcommand",
    description="My first application Command",
    guild=discord.Object(id=GUILD_ID) # remove for global commands, keep for testing in one server
)
async def first_command(interaction):
    await interaction.response.send_message("Hello!")

bot.run(TOKEN)