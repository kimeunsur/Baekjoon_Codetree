def solution(players, callings):
    pos={name:i for i, name in enumerate(players)}
    for call in callings:
        i=pos[call]
        players[i-1], players[i] = players[i], players[i-1]
        pos[players[i]]=i
        pos[players[i-1]]=i-1
    return players
