class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_of_nums = {}
        ans = []

        for i in range(0,len(nums)):
            if (target - nums[i]) in map_of_nums:
                if i < map_of_nums[target - nums[i]]:
                    ans.append(i)
                    ans.append(map_of_nums[target - nums[i]])
                else:
                    ans.append(map_of_nums[target - nums[i]])
                    ans.append(i)
                break

            map_of_nums[nums[i]] = i
        
        return ans