class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        self.res = len(wordList)
        self.found = False
        wordSet = set(wordList)

        def isValidWay(currWord, nextWord):
            valid = False

            for i in range(len(currWord)):
                if currWord[i] != nextWord[i]:
                    # If it is valid atm but we find aother 
                    # different character -> not valid anymore
                    if valid:
                        return False

                    valid = True
            
            # If 2 words are the same
            if currWord == nextWord:
                return True
                        
            return valid

        def dfs(currWord, count, currSet) -> bool:
            if currWord == endWord:
                # print("We go to this state")
                # print(currWord, count)
                # count + 1 because we are proceeding to the next word
                self.res = min(count + 1, self.res)
                self.found = True
                return
            if len(currWord) == 0:
                return

            validWays = []
            for word in currSet:
                if isValidWay(currWord, word):
                    validWays.append(word)

            print(validWays)

            # There are no valid ways
            if len(validWays) == 0:
                return
                
            for word in validWays:
                currSet.remove(word)
            
            backupWordSet = currSet.copy()
            
            for word in validWays:
                dfs(word, count + 1, backupWordSet)

            return

        dfs(beginWord, 0, wordSet)

        return 0 if not self.found else self.res

        