class Solution:

    def evalRPN(self, tokens: List[str]) -> int:
        rpn_stack = []
        for token in tokens:
            result = None
            if (token == "+"):
                second_opr = rpn_stack.pop()
                first_opr = rpn_stack.pop()
                result = first_opr + second_opr
            elif (token == "-"):
                second_opr = rpn_stack.pop()
                first_opr = rpn_stack.pop()
                result = first_opr - second_opr
            elif (token == "*"):
                second_opr = rpn_stack.pop()
                first_opr = rpn_stack.pop()
                result = first_opr * second_opr
            elif (token == "/"):
                second_opr = rpn_stack.pop()
                first_opr = rpn_stack.pop()
                neg = first_opr * second_opr < 0
                result = abs(first_opr) // abs(second_opr)
                result = result * (-1 if neg else 1)
                print(first_opr)
                print(second_opr)
                print(result)
            
            rpn_stack.append(result if (not result is None) else int(token))
            
        return rpn_stack[-1]