import discord
import os
from PIL import Image

from ..cards.characters import character

file = os.path.dirname(__file__)
path = os.path.join(file, "..images")

def spawn_embed(card_id):
    card = character(card_id)
    card_name = card["name"]
    card_description = card["description"]
    card_attack = card["atk"]
    card_defence = card["def"]
    
    embed = discord.Embed(
        title="A CHARACTER SPAWNED!"
    )