class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                substr_left, substr_right = s[l:r], s[l+1:r+1]
                return substr_left == substr_left[::-1] or substr_right == substr_right[::-1]
            l += 1
            r -= 1
        return True