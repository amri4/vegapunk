import discord
from .functions.activity import track_activity

async def on_message(message: discord.Message):
    user_id = message.author.id
    guild_id = message.guild.id
    if message.author.bot:
        return
    if message.guild is None:
        return
    track_activity(guild_id, user_id)

def setup(bot):
    bot.add_listener(on_message, "on_message")