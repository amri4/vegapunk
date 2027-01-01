from pathlib import Path
import json
import random


characters = {}
folder = Path(__file__).parent
files = list(folder.glob("*.json"))
for file in files:
    data = json.load(open(file))
    for card in data:
        characters[card["id"]] = card

def character(id, field=None):
    if id not in characters:
        return None
    
    if field is None:
        return characters[id]
    
    if field not in characters[id]:
        return None
    
    return characters[id][field]

def random_character():
    return random.choice(list(characters.keys()))