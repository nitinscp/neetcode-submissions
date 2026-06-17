class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Edge case checks
        if s == "":
            return False
        
        memo = {}

        def word_break_recursive(word:str)->bool:
            if word in memo:
                return memo[word]
            if word == "":
                return True
            
            for index in range(1, len(word)+1):
                prefix = word[:index]
                suffix = word[index:]
                if prefix in wordDict and word_break_recursive(suffix):
                    memo[word] = True
                    return True
            memo[word] = False
            return False
        
        return word_break_recursive(s)

        