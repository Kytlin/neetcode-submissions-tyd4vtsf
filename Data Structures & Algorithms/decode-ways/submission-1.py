class Solution:
    def numDecodings(self, s: str) -> int:
        prev, cur = 1, 1 if s[0] != "0" else 0

        for i in range(2, len(s) + 1):
            nxt = 0
            if s[i-1] != "0":
                nxt += cur
            if s[i-2] != "0" and int(s[i-2:i]) <= 26:
                nxt += prev
            prev, cur = cur, nxt

        return cur