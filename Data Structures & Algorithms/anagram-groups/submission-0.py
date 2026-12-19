class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        lst = []
        exists = []

        # Create a list of sorted string
        for s in strs:
            lst.append("".join(sorted(s)))

        # Loop through the sorted list and find all the same elements
        for i, sorted_str in enumerate(lst):
            if i not in exists:
                exists.append(i)
                sub_res = [strs[i]]
                for j in range(i + 1, len(lst)):
                    if lst[j] == sorted_str and j not in exists:
                        exists.append(j)
                        sub_res.append(strs[j])
                res.append(sub_res)

        return res
