class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        counted = set()
        res = 0

        for i, n in enumerate(nums):
            if i > 0 and n == nums[i - 1]: continue
            
            if i == 0 or n - 1 in counted:    
                counted.add(n)
            else:
                counted.clear()
                counted.add(n)
            
            res = max(res, len(counted))
            
        return res