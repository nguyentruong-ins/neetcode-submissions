class TrieNode:
    def __init__(self):
        self.end = False
        self.childs = {}

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.childs:
                curr.childs[c] = TrieNode()
            curr = curr.childs[c]

        curr.end = True

    def search_iter(self, word: str) -> bool:
        matched_list = deque([self.root])

        for c in word:
            curr_length = len(matched_list)
            for i in range(curr_length):
                curr = matched_list.popleft()
                
                if c == ".":
                    matched_list += [entry for entry in curr.childs.values()]
                else:
                    if c in curr.childs:
                        matched_list.append(curr.childs[c])

            if not matched_list:
                return False
        
        for matched in matched_list:
            if matched.end:
                return True

        return False

    def search(self, word: str) -> bool:
        def dfs(j, root):
            curr = root

            for i in range(j, len(word)):
                c = word[i]

                if c == ".":
                    for entry in curr.childs.values():
                        if dfs(i + 1, entry):
                            return True
                    return False
                else:
                    if c not in curr.childs:
                        return False

                    curr = curr.childs[c]
            
            return curr.end
        
        return dfs(0, self.root)

                
        
