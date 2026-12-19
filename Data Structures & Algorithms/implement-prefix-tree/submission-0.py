class PrefixTree:

    def __init__(self):
        self.root = [False, {}]

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr[1]:
                curr[1][c] = [False, {}]
            
            curr = curr[1][c]
        
        curr[0] = True

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            if c not in curr[1]:
                return False
            
            curr = curr[1][c]
        
        if not curr[0]:
            return False

        return True

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            if c not in curr[1]:
                return False
            
            curr = curr[1][c]
        
        return True
        
        