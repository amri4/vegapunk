import discord
import glob
import json


class Cards:
    def __init__(self, bot):
        self.bot = bot
        self.characters = {}
        files = glob.glob("systems/opcards/cards/*.json")
        for file in files:
            data = json.load(open(file))
            for card in data:
                self.characters[card["id"]] = card

    def character(self, id, field=None):
        if id not in self.characters:
            return None
        if field:
            return self.characters[id][field]
        if field not in self.characters[id]:
            return None
        else:
            return self.characters[id]