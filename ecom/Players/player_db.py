import json
players=[
    {'id': 1, 'name': 'jaiswal'},
    {'id': 2, 'name': 'gill'}
]
print(players)

with open('players.json', 'w') as file:
    json.dump(players, file)

with open('players.json', 'r') as file:
    players_data = json.load(file)
    print(players_data)