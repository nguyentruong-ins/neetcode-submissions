class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        """

        output = []
        stack = []

        def backtrack(cnt_open, cnt_close):
            if (cnt_open == cnt_close == n):
                output.append("".join(stack))

            if (cnt_open < n):
                stack.append("(")
                backtrack(cnt_open + 1, cnt_close)
                stack.pop()

            if (cnt_close < cnt_open <= n):
                stack.append(")")
                backtrack(cnt_open, cnt_close + 1)
                stack.pop()
                
        backtrack(0, 0)

        return output