class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
       
        i = j = 0
        while j < len(nums):
            if nums[j] == val:
                i = j
                while i < len(nums) and nums[i] == val:
                    i += 1
                if i == len(nums):
                    return j
                temp = nums[i]
                nums[i] = nums[j]
                nums[j] = temp
            j += 1
        return j



        