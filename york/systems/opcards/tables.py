import mycord

db = mycord.DB()

db.create_table(
    "user_cards",
    """
    user_id INTEGER,
    guild_id INTEGER,
    card_id TEXT,
    PRIMARY KEY (user_id, guild_id, card_id)
    """
)