import discord

async def send_error(
    interaction: discord.Interaction,
    error: Exception
):
    message = f"Something went wrong: `{error}`"

    if interaction.response.is_done():
        await interaction.followup.send(
            message,
            ephemeral=True
        )
    else:
        await interaction.response.send_message(
            message,
            ephemeral=True
        )