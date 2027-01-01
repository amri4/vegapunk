import discord

from ..cards.characters import character
from ..view import GuessView


def spawn_embed(card_id):
    card = character(card_id)
    view = GuessView(card_id)

    embed = discord.Embed()
    embed.set_image(url=card["image"])
    text = f"Can you guess the name of this character?"
    
    return embed, text, view


def reveal_card(card_id, user):
    card = character(card_id)
    card_name = card["name"]
    card_attack = card["atk"]
    card_defence = card["def"]

    return f"{user.mention} guessed the  character correctly and claimed `#{card['id']} {card_name} ATK:{card_attack}, DEF:{card_defence}`!"