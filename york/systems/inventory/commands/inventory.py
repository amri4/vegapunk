import discord
from discord import app_commands

from utils.error_handler import send_error

from ...devilfruits.functions.fruits import member_fruits
from ..functions.inventory import inventory_embed
from ..view import InventoryView

@app_commands.command(
    name="inventory",
    description="View your inventory."
)
async def inventory(
    interaction: discord.Interaction
):
    try:

        await interaction.response.send_message(
            embed=inventory_embed(interaction),
            view=InventoryView()
        )
    except Exception as error:
        await send_error(interaction, error)


def setup(bot):
    bot.tree.add_command(
        inventory
    )