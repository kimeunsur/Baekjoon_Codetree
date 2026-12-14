def solution(order):
    stack=[]
    i=1
    for x, num in enumerate(order):
        while i<=num:
            stack.append(i)
            i+=1
        if stack and stack[-1]==num:
            stack.pop()
            continue
        else:
            return x
    return len(order)
