from itertools import combinations
def solution(relation):
    n=len(relation[0])
    candidates=[]
    for i in range(1,n+1):
        for comb in combinations(range(n),i):
            #최소성
            if any(key.issubset(comb) for key in candidates):
                continue
            #유일성
            s=set()
            for row in relation:
                s.add(tuple(row[j] for j in comb))
            # 원소넣고
            if len(s)==len(relation):
                candidates.append(set(comb))
    return len(candidates)
