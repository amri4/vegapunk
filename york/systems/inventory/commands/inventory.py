import discord
from discord import app_commands

from ...berries.functions.berries import get_berries
from ...devilfruits.functions.fruits import member_fruits
from ...fragments.functions.fragments import get_fragments


@app_commands.command(
    name="inventory",
    description="View your inventory."
)
async def inventory(
    interaction: discord.Interaction
):
    guild_id = interaction.guild.id
    user_id = interaction.user.id

    berries = get_berries(
        guild_id,
        user_id
    )
    fragments = get_fragments(
        guild_id,
        user_id
    )

    fruits = len(member_fruits(user_id, guild_id))

    description = (
        f"<:berries:1550458400800776344> **Berries:** {berries:,}\n"
        f"💎 **Fragments:** {fragments:,}\n"
        f"🍈 **Devil Fruits:** {fruits:,}\n"
    )

    embed = discord.Embed(
        title=(
            f"🎒 {interaction.user.display_name}'s Inventory"
        ),
        description=description
    )

    await interaction.response.send_message(
        embed=embed
    )


def setup(bot):
    bot.tree.add_command(
        inventory
    )