class Solution:
    def isValid(self, s: str) -> bool:
        bracket_stack = []

        for bracket in s:
            print(bracket_stack)
            if bracket == "}":
                if not (bracket_stack) or bracket_stack[-1] != "{":
                    return False
                else:
                    bracket_stack.pop()

            elif bracket == "]":
                if not (bracket_stack) or bracket_stack[-1] != "[":
                    return False
                else:
                    bracket_stack.pop()

            elif bracket == ")":
                if not (bracket_stack) or bracket_stack[-1] != "(":
                    return False
                else:
                    bracket_stack.pop()

            
            else:
                bracket_stack.append(bracket)

        return True if not bracket_stack else False