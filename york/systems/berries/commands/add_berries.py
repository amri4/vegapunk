import discord
from discord import app_commands
from york.systems.berries.functions.berries import add_berries
from utils.error_handler import send_error

@app_commands.command(
    name="give_berries",
    description="give member berries"
)
@app_commands.checks.has_permissions(administrator=True)
async def give_berries(
    interaction: discord.Interaction,
    amount: int,
    member: discord.Member
):
    try:
        if amount <= 0:
            await interaction.response.send_message(
                "You can't give someone zero berries bruh 😭",
                ephemeral=True
            )
            return
        
        await add_berries(
            member.id,
            interaction.guild.id,
            amount
        )
        await interaction.response.send_message(
            f"✅ Added **{amount:,}** to **{member.display_name}'s** balance."
        )
    except Exception as error:
        await send_error(interaction, error)
    

def setup(bot):
    bot.tree.add_command(give_berries)