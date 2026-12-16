class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        cur_sum_m = cur_sum_n = max_sum = min_sum = nums[0]

        for i in range(1, len(nums)):
            cur_sum_m = max(nums[i], cur_sum_m + nums[i])
            cur_sum_n = min(nums[i], cur_sum_n + nums[i])

            max_sum = max(cur_sum_m, max_sum)
            min_sum = min(min_sum, cur_sum_n)

        total_sum = sum(nums)
        cir_sum = total_sum - min_sum

        if max_sum > 0:
            return max(max_sum, cir_sum)

        return max_sum        

        