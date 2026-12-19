class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}

        for s in strs:
            freq = 26 * [0]

            for c in s:
                freq[ord(c) - ord('a')] += 1
            
            if str(freq) in hashMap:
                hashMap[str(freq)].append(s)
            else:
                hashMap[str(freq)] = [s]
        
        return [item for item in hashMap.values()]