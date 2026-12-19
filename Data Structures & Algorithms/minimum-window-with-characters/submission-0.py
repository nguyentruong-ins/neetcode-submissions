class Solution:


    def minWindow(self, s: str, t: str) -> str:
        def checkValid(tCount, sCount):
            valid = True
            for tKey in tCount:
                if (sCount.get(tKey, 0) < tCount[tKey]):
                    valid = False
                    break
            
            return valid

        if (len(s) < len(t)): return ""

        tCount = {}
        for c in t:
            tCount[c] = tCount.get(c, 0) + 1

        result = ""
        sCount = {}
        l = 0
        for r in range(len(s)):
            sCount[s[r]] = sCount.get(s[r], 0) + 1

            # print(s[l : r + 1])
            # print(sCount)
            while(checkValid(tCount, sCount)):
                if (result == "" or len(s[l : r + 1]) < len(result)):
                    result = s[l : r + 1]

                sCount[s[l]] = max(0, sCount.get(s[l], 0) - 1)
                l += 1

        return result