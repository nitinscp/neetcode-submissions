class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

    
        stack = []
        output = [0]*(len(temperatures))

        for index in range(len(temperatures)-1, -1, -1):
            print(f"current element {temperatures[index]}")
            while stack and temperatures[stack[-1]] <= temperatures[index]:
                print(f"element pop is going to be: {temperatures[stack[-1]]} ")
                stack.pop()
            days_after = (stack[-1] - index ) if stack else 0
            stack.append(index)
            output[index] = days_after
        return output
'''
    Traverse the list backwards and fill the stack with elements lowest to greater in the stack
    it means bottom of the stack is going to have largest num
    One more observation, instead of storing number, store index of the list.
'''

        