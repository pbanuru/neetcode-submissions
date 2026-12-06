from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = list(Counter(nums).items())
        heapq.heapify(counter)
        return [v[0] for v in heapq.nlargest(k, counter, lambda a: a[1])]
