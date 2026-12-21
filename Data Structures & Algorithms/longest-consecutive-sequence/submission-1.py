class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        
        nums_set = set()

        for num in nums:
            nums_set.add(num)

        max_cons = float('-inf')
        
        for x in nums_set:
            if x-1 in nums_set:
                continue
            else:
                counter = 1
                start = x

                while start + 1 in nums_set:
                    counter += 1
                    start += 1
                
                if counter > max_cons:
                    max_cons = counter
        
        return max_cons
            

            