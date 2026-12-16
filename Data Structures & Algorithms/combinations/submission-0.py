class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []

        def dfs(comb, num_elem, i):
            if num_elem == 0:
                res.append(comb[:])
                return

            if n - i + 1 >= num_elem:
                dfs(comb, num_elem, i + 1)
                dfs(comb + [i], num_elem - 1, i + 1)

        dfs([], k, 1)
        return res