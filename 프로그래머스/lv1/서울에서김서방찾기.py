def solution(seoul):
    num=0
    for idx, name in enumerate(seoul):
        if name=="Kim":
            num=idx
    return f"김서방은 {num}에 있다"
