class Trie:
    def __init__(self):
        self.neighbors = []

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        def traverse(j, word, root, passed):
            # print(j, word, root, passed)

            if j >= len(word): return True
            c = word[j]

            for node in self.nodes[root].neighbors:
                if node not in passed:
                    if board[node[0]][node[1]] == c:
                        passed.add(node)
                        if traverse(j + 1, word, node, passed):
                            return True
                        else:
                            passed.remove(node)
            
            return False

        self.nodes = {}

        # Construct the Trie
        for i in range(len(board)):
            for j in range(len(board[i])):
                node = Trie()
                if i + 1 < len(board):
                    node.neighbors.append((i + 1, j))
                if j + 1 < len(board[i]):
                    node.neighbors.append((i, j + 1))
                if i - 1 >= 0:
                    node.neighbors.append((i - 1, j))
                if j - 1 >= 0:
                    node.neighbors.append((i, j - 1))
                
                self.nodes[(i, j)] = node
        
        result = []
        for word in words:
            first_c = word[0]
            for i, j in self.nodes.keys():
                if board[i][j] == first_c:
                    passed = set()
                    passed.add((i,j))
                    if traverse(1, word, (i, j), passed):
                        result.append(word)
                        break

        return result

                    