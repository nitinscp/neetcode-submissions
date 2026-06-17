class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}

        def solve(index1, index2)-> int:
            
            if (index1, index2) in memo:
                return memo[(index1, index2)]
            
            if index1 == len(word1):
                return len(word2)-index2
            if index2 == len(word2):
                return len(word1)-index1
            
            if word1[index1] == word2[index2] :
                result = solve(index1+1, index2+1)
            else:
                # replace
                replace_cost = 1 + solve(index1+1, index2+1)
                delete_cost = 1 + solve(index1+1, index2)
                insert_cost = 1 + solve(index1, index2+1)
                result = min(replace_cost, delete_cost, insert_cost)
            memo[(index1, index2)] = result
            return result            

        return solve(0,0)

        
        