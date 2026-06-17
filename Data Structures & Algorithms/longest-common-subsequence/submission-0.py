class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
	
        def find_LCS(index1, index2)-> int:
            if index1 == len(text1) or index2 == len(text2):
                return 0
            if (index1, index2) in memo:
                return memo[(index1, index2)]
            
            
            if text1[index1] == text2[index2]:
                result  = 1 + find_LCS(index1 + 1, index2 + 1)
            else :
                result  = max(find_LCS(index1+1, index2), find_LCS(index1, index2+1))
            memo[(index1,index2)] = result
            return result
        return find_LCS(0,0)

        