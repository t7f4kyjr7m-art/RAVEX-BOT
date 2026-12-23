
import discord
from discord.ext import commands
from discord import app_commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"RAVEX BOT online: {bot.user}")

@bot.tree.command(name="help", description="RAVEX BOT commands")
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "⚡ **RAVEX.MN BOT**\n"
        "🎫 /ticket — Support\n"
        "🏆 /rank — Rank\n"
        "💎 /vip — VIP\n"
        "🔱 /clan — Clan",
        ephemeral=True
    )

bot.run(os.environ["DISCORD_TOKEN"])
