class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        longest = 0
        for i,v in enumerate(nums):
            if v-1 not in s:
                cur = v
                while cur+1 in s:
                    cur += 1
                longest = max(longest, cur-v+1)
        return longest