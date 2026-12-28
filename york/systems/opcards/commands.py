import .cards.characters import Cards

cards = Cards(bot)

print(cards.character("100100", "name"))
print(cards.character("100100", "atk"))
print(cards.character("100100"))

def setup(bot):
    bot.tree.add_command(give_berries)