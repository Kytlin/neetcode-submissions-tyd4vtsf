from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_list = defaultdict(list)
        for s in strs:
            sorted_s = "".join(list(sorted(s)))
            anagram_list[sorted_s].append(s)

        return [ anagrams for anagrams in anagram_list.values() ]
