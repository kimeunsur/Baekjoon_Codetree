def solution(wallpaper):
    nr,nl,mr,ml=51,51,0,0
    for i in range(len(wallpaper)):
        for j in range(len(wallpaper[0])):
            if wallpaper[i][j]=='#':
                nr=min(nr,i)
                nl=min(nl,j)
                mr=max(mr,i)
                ml=max(ml,j)
    return [nr,nl,mr+1,ml+1]
