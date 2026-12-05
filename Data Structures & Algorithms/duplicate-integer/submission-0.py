class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        if len(nums) < 2:
            return False

        last = nums[0]
        for i in range(1, len(nums)):
            if last == nums[i]:
                return True
            last = nums[i]

        return False
