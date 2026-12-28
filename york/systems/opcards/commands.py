import discord
from discord import app_commands
from .cards.characters import character

cards = app_commands.Group(
    name="cards",
    description="One Piece card game"
)

@cards.command(
    name="opcard",
    description="Onepiece card game"
)
async def opcard(interaction: discord.Interaction):
    print(character("100100", "name"))
    print(character("100100", "atk"))
    print(character("100100"))
    await interaction.response.send_message("opcards!")

def setup(bot):
    bot.tree.add_command(cards)