class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        freq_map_source = Counter(s1)
        matched_freq_count = 0

        freq_window = {}
        window_length = 0
        left = right = 0


        while right < len(s2):
            char = s2[right]
            freq_window[char] = freq_window.get(char,0) + 1
                
            if (right - left + 1) == len(s1) :
                if freq_map_source == freq_window:
                    return True
                left_char = s2[left]
                
                freq_window[left_char] -=1
                if freq_window[left_char] == 0:
                    del freq_window[left_char]
                left += 1
            right += 1
        return False

            
            

        