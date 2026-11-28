import discord
import traceback


async def send_error(
    interaction: discord.Interaction,
    error: Exception
):
    error_text = "".join(
        traceback.format_exception(
            type(error),
            error,
            error.__traceback__
        )
    )

    # Discord messages have a 2000-character limit
    message = f"```py\n{error_text[-1900:]}\n```"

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