class Solution:
    def trap(self, arr: List[int]) -> int:
        n = len(arr)
        if n == 0:
            return 0

        left = [0] * n
        left[0] = arr[0]
        for k in range(1, n):
            left[k] = max(left[k - 1], arr[k])

        right = [0] * n
        right[n - 1] = arr[n - 1]
        for k in range(n - 2, -1, -1):
            right[k] = max(right[k + 1], arr[k])

        water_trapped = 0
        for k in range(n):
            water_trapped += min(left[k], right[k]) - arr[k]

        return water_trapped