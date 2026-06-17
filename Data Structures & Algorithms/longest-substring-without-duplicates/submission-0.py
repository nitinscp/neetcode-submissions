class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        	
        left = right = 0
        unique_char = set()
        max_length = 0
        while right < len(s):
            current_char = s[right]
            while left < right and current_char in unique_char:
                unique_char.remove(s[left])
                left += 1
            unique_char.add(current_char)
            max_length = max(max_length, right-left+1)
            right += 1
        return max_length


        