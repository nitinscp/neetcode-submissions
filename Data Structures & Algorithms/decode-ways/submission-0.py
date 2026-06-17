class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}
        return self.num_ways_decode(s,0,memo)

    def num_ways_decode(self, s, index, memo) -> int:
        if index == len(s):
            return 1
        if index > len(s):
            return 0
        if index in memo:
            return memo[index]
        single_digit = int(s[index])

        if single_digit == 0:
            return 0
        ways = 0
        ways += self.num_ways_decode(s, index+1, memo)

        if index + 1 < len(s) and 10 <= int(s[index:index+2]) <=26:
            ways += self.num_ways_decode(s, index+2, memo)
        memo[index] = ways
        return ways


    
        