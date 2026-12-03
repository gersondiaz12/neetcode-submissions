class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use hash map to count each number in the array

        count = {} # num : count
        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        res = []

        for key, v in sorted(count.items(), key = lambda item: item[1], reverse = True):
            if len(res) < k:
                res.append(key)
        
        return res
        
