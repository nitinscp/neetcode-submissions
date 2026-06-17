from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #grow → shrink → track best,
        freq_t = Counter(t)
        required = len(freq_t)
        formed = 0
        left = right = 0
        best_window = float('inf')
        best_window_start_index = -1
        current_window_freq = defaultdict(int)
        while right < len(s):
            current_char = s[right]
            current_window_freq[current_char]+= 1
            if current_window_freq[current_char] == freq_t[current_char]:
                formed += 1
            while required == formed:
                if best_window > (right-left + 1):
                    best_window = right-left + 1
                    best_window_start_index = left
                leftmost_char = s[left]
                current_window_freq[leftmost_char]-= 1
                if current_window_freq[leftmost_char] < freq_t[leftmost_char]:
                    formed -= 1
                left += 1
                
            right += 1

        return "" if best_window_start_index == -1 else s[best_window_start_index:best_window_start_index+best_window]
        