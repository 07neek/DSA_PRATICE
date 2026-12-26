class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            t = numbers[left] + numbers[right]
            if t == target:
                return [left + 1, right + 1]
            elif t > target:
                right -= 1
            else:
                left += 1
        return []
        
        # left = 0
        # right = left + 1 #len(numbers) - 1
        # while left < right:
        #     x = numbers[left] + numbers[right]
        #     if x == target:
        #         return [left + 1, right + 1]
        #     else:
        #         left += 1
        #         right = left + 1        