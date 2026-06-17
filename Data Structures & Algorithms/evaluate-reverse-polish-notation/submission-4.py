class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        operators = {"+", "-", "*", "/"}
        
        for token in tokens:
            # Check if the token is a number by seeing if it's NOT an operator.
            if token not in operators:
                stack.append(int(token))
            else:
                second_num = stack.pop()
                first_num = stack.pop()

                if token == '+':
                    stack.append(first_num + second_num)
                elif token == "-":
                    stack.append(first_num - second_num)
                elif token == '*':
                    stack.append(first_num * second_num)
                elif token == '/':
                    # Use int(a / b) for division that truncates toward zero.
                    stack.append(int(first_num / second_num))
                    
        # The final result is the only item left on the stack.
        return stack[0]
        