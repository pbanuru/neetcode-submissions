from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = [v[0] for v in Counter(nums).most_common(k)]
        return counter
