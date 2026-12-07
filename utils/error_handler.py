
import discord
import traceback
import io

ERROR_GUILD_ID = 1389815304137478216
ERROR_CHANNEL_ID = 1539004615276888094


async def send_error(
    interaction: discord.Interaction,
    error: Exception
):
    guild = interaction.client.get_guild(ERROR_GUILD_ID)

    if not guild:
        return

    channel = guild.get_channel(ERROR_CHANNEL_ID)

    if not isinstance(channel, discord.TextChannel):
        return

    # Get the complete traceback
    error_text = "".join(
        traceback.format_exception(
            type(error),
            error,
            error.__traceback__
        )
    )

    # Create error embed
    embed = discord.Embed(
        title="Command Error",
        description=(
            f"**Command:** `{interaction.command.name if interaction.command else 'Unknown'}`\n"
            f"**User:** {interaction.user.mention}\n"
            f"**Server:** `{interaction.guild_id}`"
        ),
        color=discord.Color.red()
    )

    embed.add_field(
        name="Error",
        value=f"```py\n{str(error)[:1000]}\n```",
        inline=False
    )

    # Create traceback attachment
    file = discord.File(
        fp=io.BytesIO(error_text.encode("utf-8")),
        filename="error_traceback.txt"
    )

    # Send error report
    await channel.send(
        embed=embed,
        file=file
    )

    # Notify the user
    message = (
        "Something went wrong. "
        "The error has been reported."
    )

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
