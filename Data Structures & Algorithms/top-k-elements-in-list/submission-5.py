class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for i in nums:
            freq_dict[i] = freq_dict.get(i,0) + 1
        sort_freq = sorted(freq_dict, key = freq_dict.get, reverse = True)
        
        return sort_freq[0:k]
