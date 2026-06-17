class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        self.output = []
        self._backtrack(0,0,n,"")
        return self.output
    def _backtrack(self, opening, closing, n, current_string):
        if len(current_string) == 2*n:
            self.output.append(current_string)
            return
        if opening < n:
            self._backtrack(opening+1, closing, n, current_string+"(")
        if closing < opening:
            self._backtrack(opening, closing+1, n, current_string+")")

        