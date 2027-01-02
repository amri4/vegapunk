import discord
from .functions.inventory import inventory_embed
from ..devilfruits.functions.fruits import devilfruits_embed, member_fruits
from ..opcards.functions.functions import collection_embed

class InventoryView(discord.ui.View):
    def __init__(self, user_id, guild_id):
        super().__init__()
        self.user_id = user_id
        self.page = 0
        
        self.add_item(CategorySelect())
        
        self.previous_button = PreviousButton()
        self.next_button = NextButton()
        
        all_fruits = member_fruits(
            user_id,
            guild_id
        )
        last_page = (len(all_fruits) - 1) // 15
        self.previous_button.disabled = True
        if last_page == 0:
            self.next_button.disabled = True
        
    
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
            label="OP Cards",
            emoji="🃏",
            value="op_cards",
            description="One Piece Card Collection"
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
            if self.view.previous_button in self.view.children:
                self.view.remove_item(self.view.previous_button)
            if self.view.next_button in self.view.children:
                self.view.remove_item(self.view.next_button)
            
            await interaction.response.edit_message(
                embed=inventory_embed(interaction),
                view=self.view
            )
        elif value == "devil_fruits":
            self.view.page = 0
           
            if self.view.previous_button not in self.view.children:
                self.view.add_item(self.view.previous_button)
            if self.view.next_button not in self.view.children:
                self.view.add_item(self.view.next_button)

            fruits = member_fruits(
                interaction.user.id,
                interaction.guild.id
            )
            last_page = (len(fruits) - 1) // 15
            self.view.previous_button.disabled = True
            self.view.next_button.disabled = last_page == 0
           
            await interaction.response.edit_message(
                embed=devilfruits_embed(interaction),
                view=self.view
            )
        elif value == "op_cards":
            if self.view.previous_button in self.view.children:
                self.view.remove_item(self.view.previous_button)
            if self.view.next_button in self.view.children:
                self.view.remove_item(self.view.next_button)

            self.view.page = 0
            embed = collection_embed(
                interaction.user.id,
                interaction.guild.id
            )
            await interaction.response.edit_message(
                embed=embed,
                view=self.view
            )


#BUTTONS (NEXT AND PREVIOUS)
class NextButton(discord.ui.Button):
    def __init__(self):
        super().__init__(
            emoji="▶️",
            style=discord.ButtonStyle.primary
        )
    async def callback(self, interaction: discord.Interaction):
        all_fruits = member_fruits(
            interaction.user.id,
            interaction.guild.id
        )
        last_page = (len(all_fruits) - 1) // 15
        if self.view.page < last_page:
            self.view.page += 1
        if self.view.page >= last_page:
            self.disabled = True
        if self.view.previous_button.disabled != False:
            self.view.previous_button.disabled = False
        await interaction.response.edit_message(
            embed=devilfruits_embed(interaction, self.view.page),
            view=self.view
        )

class PreviousButton(discord.ui.Button):
    def __init__(self):
        super().__init__(
            emoji="◀️",
            style=discord.ButtonStyle.primary
        )
        self.disabled = True
    async def callback(self, interaction: discord.Interaction):
        if self.view.page > 0:
            self.view.page -= 1
        all_fruits = member_fruits(
            interaction.user.id,
            interaction.guild.id
        )
        if self.view.page == 0:
            self.disabled = True
        self.view.next_button.disabled = False
        await interaction.response.edit_message(
            embed=devilfruits_embed(interaction, self.view.page),
            view=self.view
        )