class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        # left, right = 0, len(s)-1
        # while left<right:
        #     while not s[left].isalnum(): left+=1
        #     while not s[right].isalnum(): right-=1
        #     if s[left].lower()!=s[right].lower():
        #         return False
            
        #     left+=1
        #     right-=1

        # return True
        ns=""
        for c in s:
            if c.isalnum():
                ns+=c.lower()
        
        for i in range(len(ns)//2):
            if ns[i]!=ns[len(ns)-1-i]:
                return False
        return True
