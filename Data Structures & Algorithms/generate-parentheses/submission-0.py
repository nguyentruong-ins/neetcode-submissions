class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
            n pairs -> n open paren and n close paren
            2 -> () () -> (( ))
        """
        stack = []
        res = []

        def backtrack(openN, closeN):
            print(stack)
            if (openN == closeN and closeN == n):
                res.append("".join(stack))

            if (openN < n):
                stack.append("(")
                backtrack(openN + 1, closeN)
                stack.pop()

            if (openN > closeN):
                stack.append(")")
                backtrack(openN, closeN + 1)
                stack.pop()

        backtrack(0, 0)
        return res