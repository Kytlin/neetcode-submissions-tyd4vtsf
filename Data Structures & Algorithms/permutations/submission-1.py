class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        added = [0] * len(nums)

        def backtrack(i):
            if i == len(nums):
                res.append(perm[:])
                return

            for idx, num in enumerate(nums):
                if not added[idx]:
                    added[idx] = 1
                    perm.append(num)

                    backtrack(i+1)

                    added[idx] = 0
                    perm.remove(num)

        backtrack(0)
        return res