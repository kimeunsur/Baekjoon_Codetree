class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        if n==0:
            return
        k%=n
        def rev(l:int, r:int) -> None:
            while l<r:
                nums[l], nums[r] = nums[r], nums[l]
        rev(0,n-1)
        rev(0,k-1)
        rev(k,n-1)
