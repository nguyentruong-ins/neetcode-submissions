class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digit_chars_map = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"],
        }

        result = []
        self.subset = ""

        def dfs(i: int):
            if i >= len(digits):
                if self.subset:
                    result.append(self.subset)
                return

            chars = digit_chars_map[digits[i]]    
            for c in chars:
                self.subset += c
                dfs(i + 1)
                self.subset = self.subset[:-1]
        
        dfs(0)
        return result

        