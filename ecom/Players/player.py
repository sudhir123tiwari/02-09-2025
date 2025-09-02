players=[
    {'id': 1, 'name': 'jaiswal'},
    {'id': 2, 'name': 'gill'}
]
print(players)
player={'age': 23, 'country': 'india'}
players.append(player)
print(players)

players_dict={101:players[0], 102:players[1], 103:players[2]}
print(players_dict)
print(players_dict[102])