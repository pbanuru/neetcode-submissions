class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lefts = [1]*(len(nums)+1)
        rights = [1]*(len(nums)+2)

        for i in range(len(nums)):
            lefts[i] = lefts[i-1]*nums[i]
        for i in range(len(nums)-1, -1, -1):
            rights[i] = rights[i+1] * nums[i]
        
        res = [lefts[i-1]*rights[i+1] for i in range(len(nums))]
        return res

