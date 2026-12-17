class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        prefix_sum = [0]
        sum_t = 0
        for i in range(len(nums)):
            sum_t += nums[i]
            prefix_sum.append(sum_t)

        return max(prefix_sum) - min(prefix_sum)
        # cur_sum = 0
        # max_sum = 0

        # for i in range(len(nums)):
        #     cur_sum = max(nums[i], cur_sum + nums[i])
        #     max_sum = max(cur_sum, max_sum)

        # return abs(max_sum)