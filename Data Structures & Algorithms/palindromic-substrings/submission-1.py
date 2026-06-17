class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        str_length = len(s)
        memo = [[-1] * str_length for _ in range(str_length)]
	
        for i in range(str_length):
            for j in range(i, str_length):
                if self.solve(i,j,s, memo) is True :
                    count += 1
        return count
    def solve(self, i,j, s, memo):
        if i >= j :
            return True
        if memo[i][j] != -1:
            return memo[i][j]
        is_palindrome = 0
        
        is_palindrome = (s[i] == s[j]) and self.solve(i+1, j-1, s, memo)
        memo[i][j] = is_palindrome
        return memo[i][j]

            