from .cards.characters import character

cards = Cards(bot)

print(character("100100", "name"))
print(character("100100", "atk"))
print(character("100100"))

def setup(bot):
    bot.tree.add_command(opcard)