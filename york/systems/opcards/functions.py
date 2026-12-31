import mycord

def member_cards(user_id, guild_id):
    db.fetchall(
        "user_cards",
        "user_id = ? AND guild_id = ?",
        (user_id, guild_id)
    )