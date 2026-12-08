class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixes = [1]*len(nums)
        postfixes = [1]*len(nums)
        #l[1,1,2,6]

        # [1,2,3,4]
        #r[24,12,4,1]
        
        for i in range(1, len(nums)):
            prefixes[i] = prefixes[i-1] * nums[i-1]
        for i in range(len(nums)-2, -1, -1):
            postfixes[i] = postfixes[i+1] * nums[i+1]

        return [prefixes[i]*postfixes[i] for i in range(len(nums))]

        
        