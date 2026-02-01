from typing import List
class Solution:
    def isValid(self, s: str) -> bool:
        stack: List[str]=[]
        for ch in s:
            if ch=="{" or ch=="(" or ch=="[":
                stack.append(ch)
            elif ch=="}":
                if not stack:
                    return False
                top=stack.pop()
                if top!="{":
                    return False
            elif ch==")":
                if not stack:
                    return False
                top=stack.pop()
                if top!="(":
                    return False
            elif ch=="]":
                if not stack:
                    return False
                top=stack.pop()
                if top!="[":
                    return False
        return len(stack)==0

class Solution:
    def isValid(self, s: str) -> bool:
        stack: List[str]=[]
        pair={')':'(', '}':'{', ']':'['}

        for ch in s:
            if ch in "({[":
                stack.append(ch)
            else:
                if not stack or stack.pop()!=pair.get(ch):
                    return False
        return len(stack)==0
