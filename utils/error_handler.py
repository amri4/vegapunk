import discord


async def send_error(
    interaction: discord.Interaction,
    error: Exception
):
    message = "An unexpected error occurred. Please try again."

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

    # Print the actual error for debugging
    print(f"[ERROR] {type(error).__name__}: {error}")