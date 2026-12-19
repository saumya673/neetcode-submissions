class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map_of_counts = {}
        result = []

        for num in nums:
            map_of_counts[num] = map_of_counts.get(num,0) + 1

        arr = []
        for _ in range(len(nums)+1):
            arr.append([])
        
        for num, count in map_of_counts.items():
            arr[count].append(num)
        
        for i in range(len(arr)-1, 0, -1):
            for num in arr[i]:
                result.append(num)
                if len(result) == k:
                    return result

        return result