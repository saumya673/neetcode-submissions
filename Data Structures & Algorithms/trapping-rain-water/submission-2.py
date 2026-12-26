class Solution:
    def trap(self, arr: List[int]) -> int:
        i = 0
        j = len(arr) - 1
        left_max = 0
        right_max = 0
        water_trapped = 0

        while i < j:
            if arr[i] < arr[j]:
                left_max = max(left_max, arr[i])
                water_trapped += left_max - arr[i]
                i += 1
            else:
                right_max = max(right_max, arr[j])
                water_trapped += right_max - arr[j]
                j -= 1

        return water_trapped