import discord
import random
import string
from .cards.characters import character
from .functions.spawner import reveal_card
from .functions.functions import add_card


class GuessView(discord.ui.View):
    def __init__(self, card_id):
        super().__init__(timeout=300)
        self.card_id = card_id
        self.add_item(GuessButton(self.card_id))
        self.message = None
        self.claimed = False
        
    async def on_timeout(self):
        for item in self.children:
            item.disabled = True
        await self.message.edit(view=None)

class GuessButton(discord.ui.Button):
    def __init__(self, card_id):
        super().__init__(
            label="Guess",
            style=discord.ButtonStyle.primary
        )
        self.card_id = card_id
    async def callback(self, interaction: discord.Interaction):
        message = interaction.message
        modal = GuessModal(self.card_id, self.view, message)
        await interaction.response.send_modal(modal)


class GuessModal(discord.ui.Modal):
    def __init__(self, card_id, view, message):
        super().__init__(title="Guess the character")
        self.card_id = card_id
        self.guess_view = view
        self.message = message
        
        self.guess = discord.ui.TextInput(
            label="Character name",
            placeholder="Enter your guess..."
        )
        self.add_item(self.guess)

    async def on_submit(self, interaction: discord.Interaction):
        if self.guess_view.claimed:
            await interaction.response.send_message("This card has already been claimed", ephemeral=True)
            return

        translator = str.maketrans("", "", string.punctuation)
        guess_normalized = self.guess.value.lower().translate(translator).strip()
        card_name = character(self.card_id, "name").lower().translate(translator).strip()
        card_aliases = character(self.card_id, "aliases") or []
        accepted_names = [card_name]
        accepted_names.extend(card_aliases)
        accepted_names = [name.lower().translate(translator).strip() for name in accepted_names]

        wrong_guess = random.choice([
            "Wrong guess amigo, try again.",
            "BAHAHA, WRONNGG!",
            f"Seriously? `{self.guess.value}`?"
        ])


        if guess_normalized in accepted_names:
            await interaction.response.defer(ephemeral=True)
            self.guess_view.children[0].disabled = True
            self.guess_view.claimed = True
            to_collection = add_card(interaction.user.id, interaction.guild.id, self.card_id)
            if not to_collection:
                await interaction.response.send_message("You already own that card.")
                return
            await self.message.edit(content=reveal_card(self.card_id, interaction.user), view=self.guess_view)
        else:
            await interaction.response.send_message(wrong_guess, ephemeral=True)
        