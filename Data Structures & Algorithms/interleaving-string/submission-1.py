class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        if s1 == "" and s2 == "" and s3 == "":
            return True

        if len(s1) + len(s2) != len(s3):
            return False
        
        memo = {}

        def solve(s1_index, s2_index):
            
            if s1_index == len(s1) and s2_index == len(s2):
                return True
            
            
            state = (s1_index, s2_index)

            if state in memo:
                return memo[state]
            result_from_s1 = False
            result_from_s2 = False
            if s1_index < len(s1) and s1[s1_index] == s3[s1_index + s2_index]:
                result_from_s1 = solve(s1_index+1, s2_index)
            if s2_index < len(s2) and s2[s2_index] == s3[s1_index + s2_index]:
                result_from_s2 = solve(s1_index, s2_index+1)
            
            memo[state] = result_from_s1 or result_from_s2
            return memo[state]
            
        return solve(0,0)
        