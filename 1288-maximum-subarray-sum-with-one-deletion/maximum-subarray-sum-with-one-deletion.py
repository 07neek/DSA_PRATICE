class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        Withskip_sum = Withoutskip_sum = both = arr[0]

        for i in range(1, len(arr)):
            if Withskip_sum < 0:
                Withskip_sum = 0
            
            if arr[i] >= 0:
                Withskip_sum += arr[i]
            else:
                Withskip_sum = max(Withskip_sum + arr[i], Withoutskip_sum)
            
            if Withoutskip_sum < 0:
                Withoutskip_sum = 0
            
            Withoutskip_sum += arr[i]

            both = max(both, Withoutskip_sum, Withskip_sum)

        return both