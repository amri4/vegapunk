import discord
from .functions.activity import track_activity, reset_activity
from .functions.spawner import spawn_embed
from .cards.characters import random_character
from .view import GuessView


async def on_message(message: discord.Message):
    if message.author.bot:
        return
    if message.guild is None:
        return
    user_id = message.author.id
    guild_id = message.guild.id
    active = track_activity(guild_id, user_id)

    if active:
        card = random_character()
        embed, text = spawn_embed(card)
        view = GuessView(card_id)
        spawned_message = await message.channel.send(
            content=text,
            embed=embed,
            view=view
        )
        view.message = spawned_message
        reset_activity(guild_id)


def setup(bot):
    bot.add_listener(on_message, "on_message")