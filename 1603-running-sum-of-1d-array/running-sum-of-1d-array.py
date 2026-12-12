class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix = []
        sum = 0

        for num in nums:
            sum += num
            prefix.append(sum)

        return prefix