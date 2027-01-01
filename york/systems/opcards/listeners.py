import discord
import random
from .functions.activity import track_activity

async def on_message(message: discord.Message):
    if message.author.bot:
        return
    if message.guild is None:
        return
    user_id = message.author.id
    guild_id = message.guild.id
    active = track_activity(guild_id, user_id)

    if active:


def setup(bot):
    bot.add_listener(on_message, "on_message")