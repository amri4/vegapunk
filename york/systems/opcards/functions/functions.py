import discord
import mycord
from ..cards.characters import character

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


def collection_embed(user_id, guild_id):
    cards = member_cards(user_id, guild_id)
    description = ""
    
    if not cards:
        description = "You haven't collected any cards yet!"
    
    else:
        for card in cards:
            card_i = character(card[2])
            card_name = card_i["name"]
            card_id = card[2]
            description += f"• `#{card_id}` **{card_name}**\n\n"

        
    return discord.Embed(
        title="One Piece Card Collection",
        description=description
    )