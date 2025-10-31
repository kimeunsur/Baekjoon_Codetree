def solution(keyinput, board):
    m=(board[0]-1)//2 # 3
    n=(board[1]-1)//2 # 4
    def move(x,y,key):
        nx,ny=x,y
        if key=='left':
            nx-=1
        elif key=='right':
            nx+=1
        elif key=='up':
            ny+=1
        elif key=='down':
            ny-=1
        if abs(nx)>m:
            nx=x
        if abs(ny)>n:
            print('커')
            ny=y
        return nx,ny
    x,y=0,0
    for key in keyinput:
        x,y=move(x,y,key)
    return [x,y]
