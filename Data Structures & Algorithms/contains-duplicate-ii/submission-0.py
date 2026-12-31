class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        nearby_nums = set()
        start = 0
        
        for end in range(len(nums)):
            if nums[end] in nearby_nums:
                return True
            nearby_nums.add(nums[end])

            if end >= k:
                nearby_nums.remove(nums[start])
                start += 1

        return False