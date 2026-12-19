class Solution:
    def partitionNt(self, s: str) -> List[List[str]]:
        self.result = []
        def dfs(l: int, r: int, curr: list):
            if r == len(s):
                return

            if checkPalind(s[l : r + 1]):
                curr.append(s[l : r + 1])
                if r == len(s) - 1:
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
        
        return self.result

    def partitionRep(self, s: str) -> List[List[str]]:
        def checkPalind(check_s: str):
            l = len(check_s)
            if l == 1: return True
            for i in range(l // 2):
                if (check_s[i] != check_s[l - i - 1]):
                    return False
            return True 

        result = []
        part = []

        def dfs(i: int):
            if i == len(s):
                result.append(part.copy())
                return

            for j in range(i, len(s)):
                sub_s = s[i : j + 1]
                if checkPalind(sub_s):
                    part.append(sub_s)
                    dfs(j + 1)
                    part.pop()
        
        dfs(0)

        return result
            

    def partition(self, s: str) -> List[List[str]]:
        def checkPanlind(check_s):
            len_s = len(check_s)
            if len_s == 1: return True

            for i in range(len_s // 2):
                if check_s[i] != check_s[len_s - 1 - i]:
                    return False
            
            return True

        result = []
        subset = []

        def dfs(i: int):
            if i == len(s):
                result.append(subset.copy())
                return
            
            for j in range(i, len(s)):
                check_s = s[i : j + 1]
                if checkPanlind(check_s):
                    subset.append(check_s)
                    dfs(j + 1)
                    subset.pop()
        dfs(0)
        return result