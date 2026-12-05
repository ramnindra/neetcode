class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        output = [1 for _ in range(len(nums))]
        for i in range(len(nums) -1, 0, -1):
            product = product * nums[i]
            output[i-1] = output[i-1] * product
        product = 1
        for i in range(0, len(nums) - 1):
            product = product * nums[i]
            output[i+1] = output[i+1] * product

        return output