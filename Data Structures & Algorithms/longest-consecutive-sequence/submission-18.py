class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set(nums)
        longest = 0
        for v in vals:
            if v-1 not in vals:
                # seq start
                c = v
                while c+1 in vals:
                    c+=1
                longest = max(longest, c-v+1)
        return longest