class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        max_prefix = ""
        prefix = ""
        sorted_strs = sorted(strs, key = len)
        for i in range(len(sorted_strs[0])):
            prefix += sorted_strs[0][i]
            for j in sorted_strs:
                if j.startswith(prefix) == False:
                    return max_prefix
                
            max_prefix = prefix
        return max_prefix
        
        
                
                

       


        