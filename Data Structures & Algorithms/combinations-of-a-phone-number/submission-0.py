class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
        self.mapping = ["","", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
        self.result = []
        self._backtrack(0, digits,[])
        return self.result
    def _backtrack(self,index:int, digits:str, current_combination:List[str]):
        if index == len(digits):
            self.result.append("".join(current_combination[:]))
            return
        if index > len(digits):
            return
        current_digit = int(digits[index])
        
        for letter in self.mapping[current_digit] :
            current_combination.append(letter)
            self._backtrack(index+1, digits, current_combination)
            current_combination.pop()