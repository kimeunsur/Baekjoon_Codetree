def solution(numbers, hand):
    pos= {1: (0,0), 2:(0,1), 3:(0,2), 4:(1,0), 5:(1,1), 6:(1,2), 7:(2,0), 8:(2,1), 9:(2,2), 0:(3,1), '*':(3,0), '#':(3,2)}
    ans=''
    left,right='*','#'
    for num in numbers:
        if num in [1,4,7]:
            ans+='L'
            left=num
        elif num in [3,6,9]:
            ans+='R'
            right=num
        else:
            a=pos[num]
            l=pos[left]
            r=pos[right]
            l_d=abs(a[0]-l[0])+ abs(a[1]-l[1])
            r_d=abs(a[0]-r[0]) + abs(a[1]-r[1])
            if l_d<r_d:
                ans+='L'
                left=num
            elif l_d>r_d:
                ans+='R'
                right=num
            else:
                if hand=='right':
                    ans+='R'
                    right=num
                else:
                    ans+='L'
                    left=num
    return ans
            
