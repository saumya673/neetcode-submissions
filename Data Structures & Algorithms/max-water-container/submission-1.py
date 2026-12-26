class Solution:
    def maxArea(self, arr: List[int]) -> int:
        i, j = 0, len(arr) - 1
        max_area = 0

        while i < j:
            h = min(arr[i], arr[j])
            max_area = max(max_area, h * (j - i))

            while i < j and arr[i] <= h:
                i += 1
            while i < j and arr[j] <= h:
                j -= 1

        return max_area