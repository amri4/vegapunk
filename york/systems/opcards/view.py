import discord
import random
from .cards.characters import character
from .functions.spawner import reveal_card


wrong_guess = random.choice([
    "Wrong guess amigo, try again.",
    "BAHAHA, WRONNGG!",
    f"Seriously? `{self.guess.value}`?"
])

class GuessModal(discord.ui.Modal):
    def __init__(self, card_id):
        super().__init__(title="Guess the character")
        self.card_id = card_id
    
        self.guess = discord.ui.TextInput(
            label="Character name",
            placeholder="Enter your guess..."
        )
        self.add_item(self.guess)

    async def on_submit(self, interaction: discord.Interaction):
        guess_normalized = self.guess.value.lower().strip()
        card_name = character(self.card_id, "name").lower().strip()

        if guess_normalized == card_name:
            await interaction.response.edit_message(reveal_card(self.card_id, interaction.user))
        else:
            await interaction.response.send_message(wrong_guess)
        