class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        left_ch, right_ch = [1] * n, [1]*n
        r = [1]*n

        for i in range(1, n):
            left_ch[i] = left_ch[i - 1] * nums[i - 1]

        for i in range(n-2, -1, -1):
            right_ch[i] = right_ch[i+1] * nums[i+1]

        for i in range(n):
            r[i] = left_ch[i] * right_ch[i]

        return r
        