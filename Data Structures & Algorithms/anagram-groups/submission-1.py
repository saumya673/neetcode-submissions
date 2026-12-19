class Solution:    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        map_of_anagrams = {}
        result = []

        for i in range(0, len(strs)):
            curr_word = "".join(sorted(strs[i]))

            if curr_word not in map_of_anagrams:
                map_of_anagrams[curr_word] = []
            
            map_of_anagrams[curr_word].append(strs[i])
        
        for k,v in map_of_anagrams.items():
            result.append(v)
        
        return result

        