import discord
from discord import app_commands
import mycord
import random
from utils.error_handler import send_error

tips = [
    "'/conquest troops_dice' to recuite more soldiers",
    "'/conquest troops' to see your troops info"
]

db = mycord.DB()

db.create_table(
    "profiles",
    """
    user_id INTEGER,
    guild_id INTEGER,
    island_name TEXT,
    channel_id INTEGER,
    PRIMARY KEY(user_id, guild_id)
    """
)
db.create_table(
    "game_channels",
    """
    guild_id INTEGER PRIMARY KEY,
    category_id INTEGER
    """
)
db.create_table(
    "troops",
    """
    user_id INTEGER,
    guild_id INTEGER,
    total_troops INTEGER DEFAULT 0,
    attacking_troops INTEGER DEFAULT 0,
    defending_troops INTEGER DEFAULT 0,
    PRIMARY KEY(user_id, guild_id)
    """
)

#-----------FUNCTIONS------------
# SETUP ISLAND FORUM
async def setup_island_category(
    guild: discord.Guild,
    user: discord.Member,
    island_name: str
):

    # Get saved category
    data = db.fetchone(
        "game_channels",
        "guild_id = ?",
        (guild.id,)
    )

    category_id = data[1] if data else None

    # Check category
    category = guild.get_channel(category_id) if category_id else None

    if not isinstance(category, discord.CategoryChannel):

        category_overwrites = {
            guild.default_role: discord.PermissionOverwrite(
                view_channel=False
            )
        }

        if guild.me:
            category_overwrites[guild.me] = discord.PermissionOverwrite(
                view_channel=True,
                manage_channels=True
            )

        category = await guild.create_category(
            name="ISLAND CONQUEST",
            overwrites=category_overwrites
        )

    # Set island permissions
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(
            view_channel=False
        ),
        user: discord.PermissionOverwrite(
            view_channel=True,
            send_messages=True,
            read_message_history=True
        )
    }

    if guild.me:
        overwrites[guild.me] = discord.PermissionOverwrite(
            view_channel=True,
            send_messages=True,
            read_message_history=True,
            manage_channels=True
        )

    # Create island channel
    channel = await guild.create_text_channel(
        name=island_name,
        category=category,
        overwrites=overwrites
    )

    # Save category ID
    db.insert_replace(
        "game_channels",
        "guild_id, category_id",
        (guild.id, category.id)
    )

    return category, channel

def get_troops(user: discord.Member, guild: discord.Guild):
    troops = db.fetchone(
        "troops",
        "user_id = ? AND guild_id = ?",
        (user.id, guild.id)
    )
    return troops

async def add_troops(
    user_id: int,
    guild_id: int,
    troop_type1: str,
    amount1: int,
    troop_type2: str = None,
    amount2: int = 0
):
    allowed_types = {
        "total_troops": 2,
        "attacking_troops": 3,
        "defending_troops": 4
    }

    # Validate troop types
    if troop_type1 not in allowed_types:
        raise ValueError("Invalid first troop type")

    if troop_type2 and troop_type2 not in allowed_types:
        raise ValueError("Invalid second troop type")

    if troop_type2 == troop_type1:
        raise ValueError("Troop types must be different")

    # Get current troops
    current = db.fetchone(
        "troops",
        "user_id = ? AND guild_id = ?",
        (user_id, guild_id)
    )

    if not current:
        raise ValueError("Troop record not found")

    # Calculate new values
    new_troops = {
        troop: current[index]
        for troop, index in allowed_types.items()
    }

    new_troops[troop_type1] += amount1

    if troop_type2:
        new_troops[troop_type2] += amount2

    # Prevent negative values
    for troop in new_troops:
        new_troops[troop] = max(0, new_troops[troop])

    # Prevent invalid distribution
    assigned = (
        new_troops["attacking_troops"] +
        new_troops["defending_troops"]
    )

    if assigned > new_troops["total_troops"]:
        raise ValueError(
            "Assigned troops cannot exceed total troops"
        )

    # Update database
    db.update(
        "troops",
        """
        total_troops = ?,
        attacking_troops = ?,
        defending_troops = ?
        """,
        "user_id = ? AND guild_id = ?",
        (
            new_troops["total_troops"],
            new_troops["attacking_troops"],
            new_troops["defending_troops"],
            user_id,
            guild_id
        )
    )

    return True

async def is_own_island(interaction: discord.Interaction):

    profile = db.fetchone(
        "profiles",
        "user_id = ? AND guild_id = ?",
        (interaction.user.id, interaction.guild_id)
    )

    if not profile or profile[3] != interaction.channel_id:
        await interaction.response.send_message(
            "You can only use this command in your own island!",
            ephemeral=True
        )
        return False

    return True

#-----------COMMANDS------------
conquest_commands = app_commands.Group(
    name="conquest",
    description="island conquest commands"
)

@conquest_commands.command(
    name="create_island",
    description="create your island"
)
async def create_island(
    interaction: discord.Interaction,
    island_name: str
):
    try:
        await interaction.response.defer(ephemeral=True)
        
        player_exists = db.exists(
            "profiles",
            "user_id = ? AND guild_id = ?",
            (interaction.user.id, interaction.guild.id)
        )
    
        island_exists = db.exists(
            "profiles",
            "island_name = ? COLLATE NOCASE AND guild_id = ?",
            (island_name, interaction.guild.id)
        )
        if player_exists:
            await interaction.followup.send(
                "You already have a profile",
                ephemeral=True
            )
            return
        if island_exists:
            await interaction.followup.send(
                "This island already exists, try another name",
                ephemeral=True
            )
            return
        
        category, channel = await setup_island_category(
            interaction.guild,
            interaction.user,
            island_name
        )
        
        db.insert(
            "profiles",
            "user_id, guild_id, island_name, channel_id",
            (
                interaction.user.id,
                interaction.guild.id,
                island_name,
                channel.id
            )
        )
        
        # Create troop record
        db.insert(
            "troops",
            "user_id, guild_id",
            (
                interaction.user.id,
                interaction.guild.id
            )
        )
        
        await interaction.followup.send(
            f"Your island has been created! 🏝️\n{channel.mention}"
        )
    except Exception as error:
        await send_error(interaction, error)

@conquest_commands.command(
    name="troops_dice",
    description="roll the dice to recuite random amount of troops"
)
@app_commands.checks.cooldown(
    1, 120, key=lambda interaction: interaction.user.id
)
async def troops_dice(interaction: discord.Interaction):
    try:
        if not await is_own_island(interaction):
            return
        amount = random.randint(10, 100)
        await add_troops(interaction.user.id, interaction.guild.id,"total_troops", amount)
        embed = discord.Embed(
            title="TROOPS ADDED",
            description=f"**+{amount} soldiers** added to your troops.",
            color=discord.Color.green()
        )
        embed.set_footer(text=f"Tip: {random.choice(tips)}")
        await interaction.response.send_message(embed=embed)
    except Exception as error:
        await send_error(interaction, error)

@troops_dice.error
async def troops_dice_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.CommandOnCooldown):
        await interaction.response.send_message(f"Command on cooldown, retry after **{error.retry_after:.1f} seconds**.", ephemeral=True)

@conquest_commands.command(
    name="troops",
    description="See your current troops information"
)
async def my_troops(interaction: discord.Interaction):
    if not await is_own_island(interaction):
        return
    troops = db.fetchone(
        "troops",
        "user_id = ? AND guild_id = ?",
        (interaction.user.id, interaction.guild.id)
    )
    if not troops:
        await interaction.response.send_message(
            "You don't have a troop record!",
            ephemeral=True
        )
        return
    attacking_troops = troops[3]
    defending_troops = troops[4]
    total_troops = troops[2]
    
    assigned_troops = attacking_troops + defending_troops
    unassigned_troops = total_troops - assigned_troops

    embed = discord.Embed(
        title="YOUR TROOPS INFORMATION",
        description=(
            f"**Total troops**: {total_troops} soldiers\n"
            f"**Attacking troops**: {attacking_troops} soldiers\n"
            f"**Defending troops**: {defending_troops} soldiers\n"
            f"**Unassigned troops**: {unassigned_troops} soldiers"
        )
    )
    embed.set_footer(text=f"Tip: {random.choice(tips)}")

    await interaction.response.send_message(embed=embed)

@conquest_commands.command(
    name="distribute_troops",
    description="distribute troops to defence/attack"
)
@app_commands.choices(
    state=[
        app_commands.Choice(name="attacking troops", value="attack"),
        app_commands.Choice(name="defending troops", value="defence")
    ]
)
async def distribute_troops(interaction: discord.Interaction, state: app_commands.Choice[str], amount: int):
    try:
        if amount <= 0:
            await interaction.response.send_message("Amount of soldiers can't be equal or less than zero")
            return
        attack = state.value == "attack"
        state = "attacking_troops" if attack else "defending_troops"
        await add_troops(interaction.user.id, interaction.guild.id, state, amount)
        await interaction.response.send_message(f"{amount:,} troops added to **{'attacking troops' if attack else 'defending troops'}**")
    except Exception as error:
        await send_error(interaction, error)

def setup(bot):
    bot.tree.add_command(conquest_commands)