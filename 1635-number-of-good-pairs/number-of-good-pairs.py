class Solution(object):
    def numIdenticalPairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen = {}
        pairs = 0
        for n in nums:
            pairs += seen.get(n, 0)
            seen[n] = seen.get(n, 0) + 1
        return pairs