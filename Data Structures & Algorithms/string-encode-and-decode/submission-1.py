class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = "".join([f"{len(s)}#{s}" for s in strs])
        print(encoded_str)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        i = 0
        s_len = ""
        res = []
        while (i < len(s)):
            while (s[i] != "#"):
                s_len += s[i]
                i += 1
            i += 1
            res += [s[i : i + int(s_len)]]
            i += int(s_len)

            s_len = ""
        
        return res
