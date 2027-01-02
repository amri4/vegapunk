import discord
import mycord

db = mycord.DB()

def member_cards(user_id, guild_id):
    cards = db.fetchall(
        "user_cards",
        "user_id = ? AND guild_id = ?",
        (user_id, guild_id)
    )
    return cards


def add_card(user_id, guild_id, card_id):
    card_exists = db.fetchone(
        "user_cards",
        "user_id = ? AND guild_id = ? AND card_id = ?",
        (user_id, guild_id, card_id)
    )
    if card_exists:
        return False
    else:
        return db.insert(
            "user_cards",
            "user_id, guild_id, card_id",
            (user_id, guild_id, card_id)
        )