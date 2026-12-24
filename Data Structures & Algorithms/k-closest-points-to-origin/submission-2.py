class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = [(-(x*x + y*y), [x, y]) for x, y in points[:k]]
        heapq.heapify(heap)
        for x, y in points[k:]:
            d = x*x + y*y
            if d < -heap[0][0]:
                heapq.heapreplace(heap, (-d, [x, y]))
        return [pt for _, pt in heap]