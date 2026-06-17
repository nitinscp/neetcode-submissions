class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 0:
            return True
        if len(s) == 1:
            return False
        
        stack = []

        bracket_mapping = {']':'[',')':'(','}':'{'}

        for bracket in s:
            print(f"bracket{bracket}")
            if bracket not in bracket_mapping:
                stack.append(bracket)
            elif stack and stack[-1] == bracket_mapping[bracket]:
                stack.pop()
                continue
            else :
                return False
        return True if not stack else False

            
        