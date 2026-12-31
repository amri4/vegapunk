import discord
from discord import app_commands
from .cards.characters import character
from .functions.spawner import spawn_embed, reveal_embed

cards = app_commands.Group(
    name="cards",
    description="One Piece card game"
)

@cards.command(
    name="opcard",
    description="Onepiece card game"
)
@app_commands.choices(
    choices=[
        app_commands.Choice(name="Blurred", value="blurred"),
        app_commands.Choice(name="Normal", value="normal")
    ]
)
async def opcard(
    interaction: discord.Interaction, 
    choices: app_commands.Choice[str]
):
    card = 100100
    
    if choices.value == "blurred":
        embed, image = spawn_embed(card)
        await interaction.response.send_message(embed=embed)
    elif choices.value == "normal":
        embed, image = reveal_embed(card)
        await interaction.response.send_message(embed=embed)

def setup(bot):
    bot.tree.add_command(cards)