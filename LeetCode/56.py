from typing import List
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        intervals.sort(key=lambda x:x[0])
        merged: List[List[int]]=[]
        s,e=intervals[0][0],intervals[0][1]
        for inter in intervals[1:]:
            rs,re=inter[0],inter[1]
            if rs<=e:
                e=max(e,re)
            else:
                merged.append([s,e])
                s=rs
                e=re
        merged.append([s,e])
        return merged            
