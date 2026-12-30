class Solution:
    def numDecodings(self, s: str) -> int:
        mem = [0] * (len(s) + 1)
        mem[0] = 1
        mem[1] = 1 if s[0] != "0" else 0

        for i in range(2, len(s) + 1):
            if s[i-1] != "0":
                mem[i] += mem[i-1]
            if s[i-2] != "0" and 10 <= int(s[i-2:i]) <= 26:
                mem[i] += mem[i-2]

        return mem[-1]