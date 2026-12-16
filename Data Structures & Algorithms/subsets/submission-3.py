class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def backtrack(idx):
            if idx == len(nums):
                res.append(subset[:])
                return

            # include current number in subset
            subset.append(nums[idx])
            backtrack(idx+1)

            # or don't include
            subset.pop()
            backtrack(idx+1)

        backtrack(0)
        return res