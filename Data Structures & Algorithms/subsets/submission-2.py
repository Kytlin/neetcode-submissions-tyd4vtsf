class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(subset, idx):
            if idx == len(nums):
                res.append(subset[:])
                return

            # include current number in subset
            subset.append(nums[idx])
            backtrack(subset, idx+1)

            # or don't include
            subset.pop()
            backtrack(subset, idx+1)

        backtrack([], 0)
        return res