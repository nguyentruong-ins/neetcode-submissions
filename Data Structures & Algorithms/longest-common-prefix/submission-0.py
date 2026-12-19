class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        """
        Naive:
        - Create an empty string for the prefix
        - Loop through index ith of each string, if all the strings contain the same element in index ith, then add it to the current prefix string
        """

        pre = ""
        i = 0
        cont = True
        while cont:
            curEle = ""
            if i < len(strs[0]):
                curEle = strs[0][i]
            else:
                break

            for s in strs:
                if i >= len(s) or s[i] != curEle:
                    cont = False
                    break
            if cont:
                pre += curEle
                i += 1
        
        return pre
                
                