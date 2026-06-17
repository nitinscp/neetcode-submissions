class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_length = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                sub_string = s[i:j+1]

                freq = Counter(sub_string)
                max_freq = max(freq.values())
                if (len(sub_string)-max_freq) <=k:
                    max_length = max(max_length, len(sub_string))
        return max_length

        