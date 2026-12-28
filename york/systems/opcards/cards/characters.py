import discord
import glob
import json


characters = {}
files = glob.glob("systems/opcards/cards/*.json")
for file in files:
    data = json.load(open(file))
    for card in data:
        characters[card["id"]] = card
    print("FILES:", files)
    print("CHARACTERS:", characters)

def character(id, field=None):
    if id not in characters:
        return None
    if field:
        return characters[id][field]
    if field not in characters[id]:
        return None
    else:
        return characters[id]