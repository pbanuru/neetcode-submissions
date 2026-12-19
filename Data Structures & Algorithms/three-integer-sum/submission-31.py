class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i, vi in enumerate(nums):
            if vi > 0:
                break
            
            if i > 0 and vi == nums[i-1]:
                continue
            
            j,k = i+1, len(nums)-1
            target = -vi
            while j < k:
                total = nums[j] + nums[k]
                if total > target:
                    k -= 1
                elif total < target:
                    j += 1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
        return res
