class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        # prefix_sum = [0]
        # sum_t = 0
        # for i in range(len(nums)):
        #     sum_t += nums[i]
        #     prefix_sum.append(sum_t)

        # return max(prefix_sum) - min(prefix_sum)
        cur_sum_m = cur_sum_n = max_sum = min_sum = nums[0] 

        for i in range(1,len(nums)):
            cur_sum_m = max(nums[i], cur_sum_m + nums[i])
            cur_sum_n = min(nums[i], cur_sum_n + nums[i])

            max_sum = max(cur_sum_m, max_sum)
            min_sum = min(cur_sum_n, min_sum)

        x = abs(min_sum)
        if max_sum < x:
            return x
        return max_sum