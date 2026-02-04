from typing import List, Dict
from collections import defaultdict
import random
class RandomizedCollection:

    def __init__(self):
        self.arr: List[int]=[]
        self.pos: Dict[int,Set[int]]=defaultdict(set)

    def insert(self, val: int) -> bool:
        was_absent= len(self.pos[val])==0
        self.arr.append(val)
        self.pos[val].add(len(self.arr)-1)
        return was_absent

    def remove(self, val: int) -> bool:
        if not self.pos[val]:
            return False
        idx=self.pos[val].pop() #index of val

        last_idx=len(self.arr)-1
        last_val=self.arr[last_idx]

        if idx!=last_idx:
            self.arr[idx]=last_val

            self.pos[last_val].remove(last_idx)
            self.pos[last_val].add(idx)
        self.arr.pop()

        if not self.pos[val]:
            del self.pos[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.arr)


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
