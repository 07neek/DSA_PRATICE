class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        
        ans = float('inf')
        window = SortedList()
        
        for j in range(l, n + 1):
            window.add(prefix[j - l])
            
            idx = window.bisect_left(prefix[j]) - 1
            if idx >= 0:
                ans = min(ans, prefix[j] - window[idx])
       
            if j >= r:
                window.remove(prefix[j - r])
                
        return ans if ans != float('inf') else -1
        
        # left = right = cur_sum = 0
        # min_sum = nums[0]
        # while right < len(nums) - 1:
        #     cur_sum += nums[right]
        #     right += 1
        #     req_l = (right - left) + 1
        #     if req_l == r:
        #         right += 1
        #         cur_sum += nums[right]
        #         cur_sum -= nums[left]
        #         left += 1
        #         min_sum = min(min_sum, cur_sum)
        # return min_sum