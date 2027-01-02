class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1, n2 = len(text1), len(text2)
        cache = {}
        
        def lcs(i1, i2):
            if i1 == n1 or i2 == n2:
                return 0
            if (i1, i2) in cache:
                return cache[(i1, i2)]

            if text1[i1] == text2[i2]:
                cache[(i1, i2)] = 1 + lcs(i1+1,i2+1)
            else:
                cache[(i1, i2)] = max(lcs(i1+1,i2), lcs(i1,i2+1))

            return cache[(i1, i2)]
        
        return lcs(0, 0)