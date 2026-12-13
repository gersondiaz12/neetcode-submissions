class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = set(nums)
        res = 0

        for n in nums:
            # check if it's a start of a sequence
            if (n - 1) not in count:
                length = 1
                count.add(n)
                while (n + length) in count:
                    count.add(n + length)
                    length += 1
                
                res = max(res, length)
        
        return res