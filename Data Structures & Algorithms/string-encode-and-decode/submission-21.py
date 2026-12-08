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
            j = s.index('#', p)
            wordlen = int(s[p:j])
            next_start = j+1+wordlen
            res.append(s[j+1:next_start])
            p = next_start
        return res

