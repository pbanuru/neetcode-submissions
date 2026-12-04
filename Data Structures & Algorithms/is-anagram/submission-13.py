class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = defaultdict(int)

        for c in s:
            counts[c]+=1
        for c in t:
            counts[c]-=1

        return all(v == 0 for v in counts.values())