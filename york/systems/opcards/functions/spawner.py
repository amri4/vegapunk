import discord

from ..cards.characters import character

file = os.path.dirname(__file__)
path = os.path.abspath(os.path.join(file, "..", "images"))

def spawn_embed(card_id):
    card = character(card_id)
    embed = discord.Embed(
        title="A CHARACTER SPAWNED!"
    )
    embed.set_image(url=card["image"])

    return embed


def reveal_embed(card_id):
    card = character(card_id)
    card_name = card["name"]
    card_description = card["description"]
    card_attack = card["atk"]
    card_defence = card["def"]

    embed = discord.Embed(
        title=card_name
    )
    embed.description = card_description
    embed.add_field(
        name="ATK:",
        value=card_attack
    )
    embed.add_field(
        name="DEF:",
        value=card_defence
    )
    embed.set_image(url=card["image"])
    return embed