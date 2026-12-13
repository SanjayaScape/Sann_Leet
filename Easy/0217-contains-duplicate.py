class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = {}
        for num in nums:
            if num in seen:
                return True 
            else:
                seen[num] = 0
        return False