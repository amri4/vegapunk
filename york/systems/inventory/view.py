import discord
from .functions.inventory import inventory_embed
from ..devilfruits.functions.fruits import devilfruits_embed, member_fruits

class InventoryView(discord.ui.View):
    def __init__(self, user_id):
        super().__init__()
        self.user_id = user_id
        self.page = 0
        
        self.add_item(CategorySelect())
        self.next_button = NextButton()
        self.add_item(self.next_button)
        self.previous_button = PreviousButton()
        self.add_item(self.previous_button)
    
    async def interaction_check(self, interaction: discord.Interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message(
                "This isn't your inventory",
                ephemeral=True
            )
            return False
        else:
            return True

class CategorySelect(discord.ui.Select):
    options = [
        discord.SelectOption(
            label="Main",
            emoji="🏠",
            value="main",
            description="main inventory"
        ),
        discord.SelectOption(
            label="DevilFruits",
            emoji="🍈",
            value="devil_fruits",
            description="devilfruits inventory"
        )
    ]
    def __init__(self):
        super().__init__(options=self.options)

    async def callback(self, interaction: discord.Interaction):
        value = self.values[0]

        if value == "main":
            await interaction.response.edit_message(
                embed=inventory_embed(interaction),
                view=self.view
            )
        elif value == "devil_fruits":
            await interaction.response.edit_message(
                embed=devilfruits_embed(interaction),
                view=self.view
            )


#BUTTONS (NEXT AND PREVIOUS)
class NextButton(discord.ui.button):
    def __init__(self):
        super().__init__(
            emoji="▶️",
            style=discord.ButtonStyle.primary
        )
    async def callback(self, interaction: discord.Interaction):
        self.view.page += 1
        devilfruits_embed(interaction, self.view.page)
        all_fruits = member_fruits(
            interaction.user.id,
            interaction.guild.id
        )
        last_page = (len(all_fruits) - 1) // 15

        if self.view.page == last_page:
            self.disabled = True
        if self.view.previous_button.disabled != False:
            self.view.previous_button.disabled = False
        await interaction.response.edit_message(
            embed=devilfruits_embed(interaction, self.view.page),
            view=self.view
        )

class PreviousButton(discord.ui.button):
    def __init__(self):
        super().__init__(
            emoji="◀️",
            style=discord.ButtonStyle.primary
        )
    async def callback(self, interaction: discord.Interaction):
        self.view.page -= 1
        devilfruits_embed(interaction, self.view.page)
        all_fruits = member_fruits(
            interaction.user.id,
            interaction.guild.id
        )
        if self.view.page == 0:
            self.disable = True
        if self.view.next_button.disabled != False:
            self.view.next_button.disable = False
        await interaction.response.edit_message(
            embed=devilfruits_embed(interaction, self.view.page),
            view=self.view
        )