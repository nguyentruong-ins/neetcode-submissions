class TrieNode:
    def __init__(self, c: str, end: bool):
        self.c = c
        self.end = end
        self.childs = {}

class WordDictionary:

    def __init__(self):
        self.root = TrieNode("", True)

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.childs:
                curr.childs[c] = TrieNode(c, False)
            curr = curr.childs[c]

        curr.end = True

    def search(self, word: str) -> bool:
        def print_matched(matched_list):
            for matched in matched_list:
                print(matched.c, end=", ")
            print()

        matched_list = deque([self.root])

        for c in word:
            print("Word:", c)

            curr_length = len(matched_list)

            print("Matched List Before:")
            print_matched(matched_list)
            for i in range(curr_length):
                curr = matched_list.popleft()
                
                if c == ".":
                    matched_list += [entry for entry in curr.childs.values()]
                else:
                    if c in curr.childs:
                        matched_list.append(curr.childs[c])

            if not matched_list:
                return False
                    
            print("Matched List After:")
            print_matched(matched_list)
            print("*****")
        
        for matched in matched_list:
            print("Matched:", matched.c, matched.end)
            if matched.end:
                return True

        return False
                
        
