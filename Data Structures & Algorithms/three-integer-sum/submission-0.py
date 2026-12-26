class Solution:
    def two_sum(self, arr: List[int], k, target) -> List[List[int]]:
        map_num = {}
        pairs = []

        for i in range(k,len(arr)):
            if target-arr[i] in map_num:
                pairs.append([arr[i], target-arr[i]])
            else:
                map_num[arr[i]] = i
        
        return pairs

    def threeSum(self, arr: List[int]) -> List[List[int]]:
        result = set()
        for i in range(0, len(arr)-2):
            new_target = 0 - (arr[i])
            two_arr = self.two_sum(arr,i+1,new_target)
            for array in two_arr:
                array.append(arr[i])
                result.add(tuple(sorted(array)))
        
        return [list(t) for t in result]