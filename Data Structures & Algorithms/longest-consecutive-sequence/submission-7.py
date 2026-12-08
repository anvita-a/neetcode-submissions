class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        max_len = 0
        for i in set_nums:
            if i-1 in set_nums:
                continue
            start = i - 1
            window = 0
            while start + 1 in set_nums:
                window += 1
                start += 1
            
            max_len = max(max_len, window)
        return max_len


