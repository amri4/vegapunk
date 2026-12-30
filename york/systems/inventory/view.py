import discord
from .functions.inventory import inventory_embed
from ..devilfruits.functions.fruits import devilfruits_embed

class InventoryView(discord.ui.View):
    def __init__(self, user_id):
        super().__init__()
        select = CategorySelect()
        self.add_item(select)
        self.user_id = user_id
    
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