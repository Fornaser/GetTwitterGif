import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import re

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!',intents=intents)

@bot.event
async def on_ready():
    print(f"We're ready to go, {bot.user.name}")

@bot.event
async def on_message(message):
    if not message.author.bot and getattr(message.channel, "name", None) == "get-gifs":
        updated_content = re.sub(
            r"https://x\.com/",
            "https://fixupx.com/",
            message.content,
        )
        if updated_content != message.content:
            await message.channel.send(updated_content)
            await message.delete()

    await bot.process_commands(message)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
