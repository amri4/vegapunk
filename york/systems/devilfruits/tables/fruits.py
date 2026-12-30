import mycord


db = mycord.DB()


db.create_table(
    "devil_fruits",
    """
    id TEXT PRIMARY KEY,
    name TEXT,
    emoji TEXT,
    rarity TEXT,
    tradeable INTEGER DEFAULT 1,
    sell_value INTEGER DEFAULT 0
    """
)
db.create_table(
    "user_fruits",
    """
    id TEXT PRIMARY KEY,
    user_id INTEGER,
    guild_id INTEGER,
    amount INTEGER,
    PRIMARY KEY(user_id, guild_id)
    """
)