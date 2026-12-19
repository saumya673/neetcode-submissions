class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map_of_counts = {}
        result = []

        for i in range(0, len(nums)):
            map_of_counts[nums[i]] = map_of_counts.get(nums[i],0) + 1

        while k > 0:
            max_count = float('-inf')
            for key,value in map_of_counts.items():
                if value > max_count:
                    max_count = value
                    max_key = key
            
            result.append(max_key)
            del map_of_counts[max_key]
            k -= 1
        
        return result