class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        def canFinish(k):
            rem_hrs = h
            for bananas in piles:
                rem_hrs -= -(-bananas // k)
                if rem_hrs < 0:
                    return False
            return True

        while l <= r:
            mid = l + (r-l) // 2
            if canFinish(mid):
                r = mid - 1
            else:
                l = mid + 1

        return r + 1