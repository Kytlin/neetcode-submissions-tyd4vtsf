class Solution:

    def encode(self, strs: List[str]) -> str:
        lengths = []
        for word in strs:
            lengths.append(str(len(word)) + "#" + word)
        return "".join(lengths)

    def decode(self, s: str) -> List[str]:
        decoded_list = []
        idx, word_len = 0, 0

        while idx < len(s):
            c = s[idx]
            if c == "#": # first occurence of hash symbol 
                decoded_list.append(s[idx+1:idx+word_len+1]) 
                idx += word_len + 1
                word_len = 0 
            else:  
                word_len = 10 * word_len + int(c)
                idx += 1

        return decoded_list