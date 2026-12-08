class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        countSet = set()
        l = 0
        res = 0

        for r in range(len(s)):
            while s[r] in countSet:
                countSet.remove(s[l])
                l += 1

            countSet.add(s[r])
            res = max(res, r - l + 1)
        
        return res