class Solution:
    def isPalindrome(self, s: str) -> bool:
        palin_lst = []
        for i in s:
            if i.isalnum():
                palin_lst.append(i.lower())
        palin_str = "".join(palin_lst)
        l = 0
        r = len(palin_str) - 1
        while l < r:
            if palin_str[l] == palin_str[r]:
                r -= 1
                l += 1
            else:
                return False
        return True
