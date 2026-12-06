class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = defaultdict(list)
        for string in strs:
            counts = Counter(string)
            anagram_groups[frozenset(counts.items())].append(string)
        return list(anagram_groups.values())
