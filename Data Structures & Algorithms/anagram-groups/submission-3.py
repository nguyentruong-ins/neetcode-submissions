class Solution:
    def calculateFreq(self, strg):
        freq = [0] * 26
        for s in strg:
            id = ord(s) - ord('a')
            freq[id] += 1
        return str(freq)
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        - For each str -> we will need to know where the group they are belong to
            - one way is sorting the string -> it comes with the complexity that is around n * mlogm
            - another way is using the freq of the element
        """
        ans = []
        freq2strs = defaultdict(list)
        for str in strs:
            freq = self.calculateFreq(str)
            freq2strs[freq].append(str)
        
        for v in freq2strs.values():
            ans.append(v)
        
        return ans

