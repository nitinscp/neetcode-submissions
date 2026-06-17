class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        memo = {}
        max_length = 0
        max_length_start = 0

        def is_palindrome(start_index, end_index):
            if start_index >= end_index:
                return True
            
            if (start_index, end_index) in memo:
                return memo[(start_index, end_index)]
            
            is_this_palindrome = False		
            if s[start_index] != s[end_index] :
                is_this_palindrome = False
            elif s[start_index] == s[end_index] and is_palindrome(start_index+1, end_index-1):
                is_this_palindrome = True	
            memo[(start_index, end_index)] = is_this_palindrome
            return is_this_palindrome
        
        for i in range(n):
                for j in range(i, n):
                    if(is_palindrome(i,j)):
                        current_length = j-i +1
                        if current_length > max_length:
                            max_length = current_length
                            max_length_start = i		

        return s[max_length_start:max_length_start+max_length]

        