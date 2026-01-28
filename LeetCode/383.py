from collections import defaultdict

class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        dic=defaultdict(int)
        for ch in magazine:
            dic[ch]+=1
        for ch in ransomNote:
            dic[ch]-=1
            if dic[ch]<0:
                return False
        return True
