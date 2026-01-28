class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        pos = 0
        for ch in t:
            if pos<len(s) and s[pos]==ch:
                pos+=1
        if pos==len(s):
            return True
        return False
