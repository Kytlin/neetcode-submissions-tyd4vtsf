class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        def valid_substr_palin(left, right, mismatch):
            while left < right:
                if s[left] != s[right] and mismatch:
                    return False

                if s[left] != s[right]:
                    return valid_substr_palin(left+1, right, True) or valid_substr_palin(left, right-1, True)

                left += 1
                right -= 1

            return True

        return valid_substr_palin(0, len(s)-1, False)