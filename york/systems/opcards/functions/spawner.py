 from ..cards.characters import character

def spawn_embed(card_id):
    character = character(card_id)
    name = character(card_id, "name")
    description = character(card_id, "description")
    attack = character(card_id, "atk")
    defence = character(card_id, "def")
    
    embed = discord.Embed(
        title=
    )