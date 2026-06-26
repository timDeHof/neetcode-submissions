class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        n = len(nums)
        for index, num in enumerate(nums):
            if (nums[index] in seen):
                return True
            seen.add(nums[index])
        return False
            