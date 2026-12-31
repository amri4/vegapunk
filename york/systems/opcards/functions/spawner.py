 from ..cards.characters import character

def spawn_embed(card_id):
    character = character(card_id)
    card_name = character(card_id, "name")
    card_description = character(card_id, "description")
    card_attack = character(card_id, "atk")
    card_defence = character(card_id, "def")
    
    embed = discord.Embed(
        title="A CHARACTER SPAWNED!"
    )
    embed.add_field(
        name=""
    )