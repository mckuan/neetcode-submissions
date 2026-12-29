class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}
           
        for i in range (len(nums)):
            x = target - nums[i]
            if x in numMap and numMap[x] != i:
                return [numMap[x], i]
            numMap[nums[i]] = i
