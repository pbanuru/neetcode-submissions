class Solution:
    def trap(self, height: List[int]) -> int:
        l,r = 0, len(height)-1

        maxl,maxr = 0, 0
        res = 0

        while l < r:
            maxl, maxr = max(maxl,height[l]), max(maxr,height[r])
            if height[l] < height[r]:
                res += max(0, maxl-height[l])
                l += 1
            else:
                res += max(0, maxr-height[r])
                r -= 1
        return res


