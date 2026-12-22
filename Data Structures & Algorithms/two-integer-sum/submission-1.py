class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        for i in range(len(nums)):
            if i == 0:
                nums_dict[nums[i]] = i
            if i != 0:
                j_key = target - nums[i]
                if j_key in nums_dict:
                    return [nums_dict[j_key], i]
                nums_dict[nums[i]] = i
