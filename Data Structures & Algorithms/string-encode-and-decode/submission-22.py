class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)
    # len(s): 9
    # 2#hi 3#you
    # 0123 45678
    def decode(self, s: str) -> List[str]:
        res = []
        p = 0
        while p < len(s):
            hash_p = s.index('#', p)
            word_len = int(s[p:hash_p])
            word_start = hash_p + 1
            next_beginning = word_start + word_len
            res.append(s[word_start:next_beginning])
            p = next_beginning
        return res

