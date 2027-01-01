import discord
from utils.error_handler import send_error
from discord import app_commands
from .functions.spawner import spawn_embed, reveal_card
from .cards.characters import random_character
from .view import GuessView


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
    try:
        card = random_character()
    
        if choices.value == "blurred":
            embed, text = spawn_embed(card)
            view = GuessView(card_id)
            spawned_message = await interaction.response.send_message(
                content=text,
                embed=embed,
                view=view
            )
            view.message = spawned_message
        elif choices.value == "normal":
            message = reveal_embed(card, interaction.user)
            await interaction.response.send_message(message)
    except Exception as error:
        await send_error(interaction, error)

def setup(bot):
    bot.tree.add_command(cards)