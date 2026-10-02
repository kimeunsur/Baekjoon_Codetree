def solution(elements):
    n=len(elements)
    elements=elements*2
    sums=set()
    for start in range(n): # 0~4
        total=0
        for end in range(start,start+n):
            total+=elements[end]
            sums.add(total)
    return len(sums)
