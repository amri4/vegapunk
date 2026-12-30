import mycord
import discord


db = mycord.DB()


def new_fruit(
    fruit_id,
    name,
    emoji,
    rarity,
    tradeable=True,
    sell_value=0
):
    db.insert_replace(
        "devil_fruits",
        "id, name, emoji, rarity, tradeable, sell_value",
        (
            fruit_id,
            name,
            emoji,
            rarity,
            int(tradeable),
            sell_value
        )
    )


def add_fruit(user_id, guild_id, id, amount):
    fruits = db.fetchone(
        "devil_fruits",
        "id = ?",
        (id,)
    )
    if not fruits:
        return
        
    claimed = db.fetchone(
        "user_fruits",
        "id = ?, user_id = ?, guild_id = ?",
        (id, user_id, guild_id)
    )
    if claimed:
        db.update(
            "user_fruits",
            "amount = amount + ?",
            "user_id = ? AND guild_id = ?",
            (int(amount), user_id, guild_id)
        )
    else:
        db.insert(
            "user_fruits",
            "id, user_id, guild_id, amount",
            (id, user_id, guild_id, int(amount))
        )


def member_fruits(user_id, guild_id):
    fruits = db.fetchall("user_fruits")
    result = [
        fruit
        for fruit in fruits
        if fruit[1] == user_id and fruit[2] == guild_id
    ]
    return result


def get_fruit(fruit_id):
    return db.fetchone(
        "devil_fruits",
        "id = ?",
        (fruit_id,)
    )


def get_fruits():
    return db.fetchall(
        "devil_fruits"
    )


def update_fruit(
    fruit_id,
    set_values,
    values
):
    db.update(
        "devil_fruits",
        set_values,
        "id = ?",
        (
            *values,
            fruit_id
        )
    )


def remove_fruit(fruit_id):
    db.delete(
        "devil_fruits",
        "id = ?",
        (fruit_id,)
    )


def devilfruits_embed(interaction, page=0):
    user_id = interaction.user.id
    guild_id = interaction.guild.id
    all_fruits = member_fruits(user_id, guild_id)

    start_of_page = page * 15
    end_of_page = start_of_page + 15
    fruits = all_fruits[start_of_page:end_of_page]

    description = ""

    if not all_fruits:
        description = "You don't own any devil fruits yet."
    elif not fruits:
        description = "No fruits on this page."
    else:
        for fruit in fruits:
            fruit_id = fruit[0]
            amount = fruit[3]
            fruit_i = get_fruit(fruit_id)
            name = fruit_i[1]
            emoji = fruit_i[2]
            text = f"• {emoji} **{name}** {amount}\n"
            description += text
        
    embed = discord.Embed(
        title="🍈 Devil Fruits",
        description=description
    )
    return embed