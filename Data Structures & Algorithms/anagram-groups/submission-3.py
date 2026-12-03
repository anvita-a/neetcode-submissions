from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_anagram = {}
        for i in strs:
            key = tuple(sorted(i))
            if key in dict_anagram:
                dict_anagram[key].append(i)
            else:
                dict_anagram[key] = [i]
        return list(dict_anagram.values())
        
           
        



        