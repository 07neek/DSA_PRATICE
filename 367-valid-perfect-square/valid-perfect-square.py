class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num < 2:
            return True
        left, right = 2, num // 2

        while left <= right:
            mid = (left + right) // 2
            squa = mid * mid
            if num == squa:
                return True
            elif squa < num:
                left = mid + 1
            else:
                right = mid - 1
        return False