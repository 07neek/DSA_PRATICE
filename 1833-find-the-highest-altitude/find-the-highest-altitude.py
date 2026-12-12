class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        max_alt = 0
        sum_ = 0

        for num in gain:
            sum_ += num
            max_alt = max(max_alt, sum_)

        return max_alt