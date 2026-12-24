class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        largest_elems = []
        for i, num in enumerate(nums):
            heapq.heappush(largest_elems, num)
            if i >= k:
                heapq.heappop(largest_elems)
        return largest_elems[0]