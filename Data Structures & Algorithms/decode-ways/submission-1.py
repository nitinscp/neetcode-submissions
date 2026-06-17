class Solution:
    def numDecodings(self, s: str) -> int:
        cache = {}
        def solve(index, s):
            if index == len(s):
                return 1
            if index > len(s):
                return 1
            if s[index] == '0':
                return 0
            if index in cache :
                return cache[index]
                
            one_way = solve(index+1,s)
            second_way = 0
            twodigit = int(s[index: index+2])
            if 10 <= twodigit <= 26:
                second_way = solve(index+2,s)
            cache[index] = one_way+second_way
            return cache[index]

        return solve(0,s)
        

'''
In this problem, for a given string, at every index, I have two choices.
either to take two digits together or take only one digit.
so for a given n length of string.
'''