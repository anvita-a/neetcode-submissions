class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        count_dict = {}
        for i in nums:
            count_dict[i] = count_dict.get(i,0) + 1
        for j in count_dict:
            if count_dict[j] > (n//2):
                return j
        