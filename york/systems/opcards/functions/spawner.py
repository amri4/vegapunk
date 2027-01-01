import discord

from ..cards.characters import character


def spawn_embed(card_id):
    card = character(card_id)
    
    return f"Can you guess the name of this character?\n{card['image']}"


def reveal_embed(card_id, user):
    card = character(card_id)
    card_name = card["name"]
    card_description = card["description"]
    card_attack = card["atk"]
    card_defence = card["def"]

    return f"{user.mention} guessed the  character correctly and claimed **{card_name}**!\n**"