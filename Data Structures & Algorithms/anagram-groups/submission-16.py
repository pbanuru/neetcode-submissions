from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = defaultdict(list)
        for string in strs:
            key = [0]*26
            for c in string:
                key[ord(c)-ord('a')]+=1
            anagram_groups[tuple(key)].append(string)
        return [v for v in anagram_groups.values()]
    