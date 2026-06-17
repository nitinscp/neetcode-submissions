class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = right = 0
        char_freq_map = {}
        max_freq_count = 0
        max_length = 0
        while right in range(len(s)):
            current_char = s[right]
            char_freq_map[current_char] = char_freq_map.get(current_char,0) + 1
            max_freq_count = max(max_freq_count, char_freq_map[current_char])

            window_length = right-left+1
            
            if window_length - max_freq_count > k:
                left_char = s[left]
                char_freq_map[left_char] -= 1
                left += 1
            
            max_length = max(max_length, right-left+1)
            right +=1
        return max_length
                


        