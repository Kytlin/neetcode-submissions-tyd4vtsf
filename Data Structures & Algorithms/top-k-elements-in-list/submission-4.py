from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        
        freq_count = Counter(nums)
        buckets = [[] for _ in range(n+1)]

        for num, count in freq_count.items():
            buckets[count].append(num)

        res = []
        top_freq_elems = 0
        for count in range(n, 0, -1):
            if top_freq_elems >= k:
                break
            res += buckets[count]
            top_freq_elems += len(buckets[count])

        return res[:k]