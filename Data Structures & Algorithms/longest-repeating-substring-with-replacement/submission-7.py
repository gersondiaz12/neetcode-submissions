class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        res = 0
        counted = {} # num : count

        for r in range(len(s)):
            counted[s[r]] = 1 + counted.get(s[r], 0)

            if (r - l + 1) - max(counted.values()) > k:
                counted[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
        
        return res
            
