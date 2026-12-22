class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_set = Counter(nums)
        return sum(nums_set.values()) > len(nums_set.keys())
