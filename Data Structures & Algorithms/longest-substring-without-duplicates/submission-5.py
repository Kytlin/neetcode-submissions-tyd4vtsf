class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars_in_window = set()
        max_window_len, cur_window_len = 0, 0

        start = 0
        for end in range(len(s)):
            while s[end] in chars_in_window:
                chars_in_window.remove(s[start])
                cur_window_len -= 1
                
                start += 1

            chars_in_window.add(s[end])
            cur_window_len += 1

            max_window_len = max(max_window_len, cur_window_len)

        return max_window_len