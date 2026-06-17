class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        memo = {}
        def dfs(index_s, index_t)->int:
            if index_t == len(t):
                return 1
            if index_s >= len(s):
                return 0

            if (index_s, index_t) in memo:
                return memo[(index_s,index_t)]
            
            skip = dfs(index_s+1, index_t)
            take = 0
            if s[index_s] == t[index_t] :
                take = dfs(index_s+1, index_t+1)
            memo[(index_s,index_t)] = skip + take
            return memo[(index_s,index_t)]
        return dfs(0,0)