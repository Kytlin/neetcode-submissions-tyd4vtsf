from functools import reduce

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [0] * n

        total_nonzero_prod = 1
        zero_exists, zero_idx = False, -1
        for i, num in enumerate(nums):
            if num == 0 and zero_exists:
                return output
            elif num == 0:
                zero_exists, zero_idx = True, i
            else:
                total_nonzero_prod *= num

        print(total_nonzero_prod)
        if zero_exists:
            output[zero_idx] = total_nonzero_prod
            return output

        # from here, nums has no zero entries
        for i, num in enumerate(nums):
            output[i] = int(total_nonzero_prod / num)

        return output