class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = nums

        def backtrack(i):
            if i == len(nums) - 1:
                res.append(perm[:])
                return

            for j in range(i, len(nums)):
                perm[i], perm[j] = perm[j], perm[i]
                backtrack(i+1)
                perm[i], perm[j] = perm[j], perm[i]

        backtrack(0)
        return res