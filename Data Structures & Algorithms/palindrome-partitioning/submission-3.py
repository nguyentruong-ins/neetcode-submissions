class Solution:
    def partition(self, s: str) -> List[List[str]]:
        self.result = []
        def dfs(l: int, r: int, curr: list):
            if r == len(s):
                return

            if checkPalind(s[l : r + 1]):
                curr.append(s[l : r + 1])
                print("Palindrome:", s[l : r + 1])
                if r == len(s) - 1:
                    print("Result append", curr)
                    self.result.append(curr.copy())
                    return

                for i in range(1, len(s) - r):
                    dfs(r + 1, r + i, curr.copy())

        def checkPalind(check_s: str):
            l = len(check_s)
            if l == 1: return True
            for i in range(l // 2):
                if (check_s[i] != check_s[l - i - 1]):
                    return False
            return True 
        
        for i in range(len(s)):
            dfs(0, i, [])
        
        print("Final result", self.result)
        return self.result