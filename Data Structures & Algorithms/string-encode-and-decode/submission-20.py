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
            word_len = 0
            while p < len(s) and s[p].isdigit():
                word_len = word_len*10 + int(s[p])
                p+=1
            res.append(s[p+1:p+1+word_len])
            p += 1+word_len
        return res
