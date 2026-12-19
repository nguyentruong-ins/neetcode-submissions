class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordSet = set(wordDict)
        memory = {len(s): True}

        def dfs(start: int) -> bool:
            if start >= len(s): 
                return True
            
            if start in memory:
                return memory[start]

            for i in range(start, len(s)):
                word = s[start : i + 1]

                if word in wordSet:
                    if ((i + 1) in memory and memory[i + 1]) or dfs(i + 1):
                        memory[start] = True
                        return True
                        
            memory[start] = False
            return False

        result = dfs(0)
        print(memory)

        return result