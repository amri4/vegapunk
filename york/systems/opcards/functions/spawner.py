import discord
import os
from PIL import Image, ImageFilter
from io import BytesIO

from ..cards.characters import character

file = os.path.dirname(__file__)
path = os.path.abspath(os.path.join(file, "..", "images"))

def spawn_embed(card_id):
    image_file = f"{card_id}.png"
    image_path = os.path.join(path, image_file)
    image = Image.open(image_path)
    blurred_image = ImageFilter.GaussianBlur(radius=15)
    blurred_image = image.filter(blurred_image)

    buffer = BytesIO()
    blurred_image.save(buffer, format="PNG")
    buffer.seek(0)
    blurred_image = discord.File(buffer, filename="mystery.png")
   
    card = character(card_id)
    
    embed = discord.Embed(
        title="A CHARACTER SPAWNED!"
    )
    embed.add_field(
        name="ATK:",
        value=card_attack
    )
    embed.add_field(
        name="DEF",
        value=card_defence
    )
    embed.set_image(url="attachment://mystery.png")

    return embed


def reveal_embed(card_id):
    card = character(card_id)
    card_name = card["name"]
    card_description = card["description"]
    card_attack = card["atk"]
    card_defence = card["def"]

    image_file = f"{card_id}.png"
    image_path = os.path.join(path, image_file)
    image = Image.open(image_path)
    norm_image = discord.File(filename="character.png")

    embed = discord.Embed(
        title=card_name,
        description="No info"
    )
    embed.description = description
    embed.add_field(
        name="ATK:",
        value=card_attack
    )
    embed.add_field(
        name="DEF:",
        value=card_defence
    )
    