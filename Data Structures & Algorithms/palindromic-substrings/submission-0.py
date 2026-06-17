class Solution:
    def countSubstrings(self, s: str) -> int:
        
        self.count = 0

        for index in range(len(s)):
            self._expand_around_center(s,index,index)
            self._expand_around_center(s,index,index+1)
        return self.count

    def _expand_around_center(self,s:str, left:int, right:int):

        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
            self.count += 1
        