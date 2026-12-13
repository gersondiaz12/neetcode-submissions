class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count = set() # use hashset to track dupes
        l = 0
        res = 0

        for r in range(len(s)):
            # check if it's a dupe
            while s[r] in count:
                count.remove(s[l])
                l += 1

            count.add(s[r])
            res = max(res, r - l + 1)

        return res