class Solution:
    def wordBreakNt(self, s: str, wordDict: List[str]) -> bool:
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
        return result

    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {len(s): True}

        def dfs(i):
            if i in memo:
                return memo[i]

            # This loops through the wordDict list instead because the wordDict's size is smaller than the s's size
            # The time complexity multiplies with t because of the equal operator for 2 string will have O(t) with t is the string's length
            for w in wordDict:
                if (i + len(w)) <= len(s) and s[i : i + len(w)] == w:
                    if dfs(i + len(w)):
                        memo[i] = True
                        return True
            
            memo[i] = False
            return False

        return dfs(0)